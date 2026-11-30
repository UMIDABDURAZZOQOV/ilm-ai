import os
import re

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from services.auth_deps import verify_user_access, ensure_own_user, get_authenticated_user_id
from pydantic import BaseModel, field_validator
from starlette.concurrency import run_in_threadpool

from services import ilm_access
from services.db import get_db
from services.users import (
    create_user,
    find_user_by_email,
    is_ilm_access_alias,
    verify_login,
    set_email_verified,
    update_password,
)
from services.tokens import create_access_token, create_refresh_token, revoke_refresh_token
from services.google_oauth import get_google_auth_url, handle_google_callback, is_google_oauth_enabled
from services.monitoring import track_user_signup, track_user_login
from services.verification import issue_code, check_code

router = APIRouter(prefix="/auth", tags=["auth"])

EMAIL_PATTERN = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

# Temporary switch: while email delivery is being sorted out on prod, set
# REQUIRE_EMAIL_VERIFICATION=false to let users sign up and log in immediately
# without an email code. Set it back to true (or remove it) to re-enable.
REQUIRE_EMAIL_VERIFICATION = os.environ.get("REQUIRE_EMAIL_VERIFICATION", "true").strip().lower() not in ("false", "0", "no", "off")


def email_free_authentication():
    return os.getenv("EMAIL_FREE_AUTHENTICATION") == "true"


class SignupRequest(BaseModel):
    name: str
    email: str
    password: str

    @field_validator("name")
    @classmethod
    def name_valid(cls, v: str) -> str:
        v = v.strip()
        if len(v) < 2:
            raise ValueError("Name must be at least 2 characters")
        return v

    @field_validator("email")
    @classmethod
    def email_valid(cls, v: str) -> str:
        v = v.strip().lower()
        if not EMAIL_PATTERN.match(v) or is_ilm_access_alias(v):
            raise ValueError("Invalid email address")
        return v

    @field_validator("password")
    @classmethod
    def password_valid(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters")
        return v


class LoginRequest(BaseModel):
    email: str
    password: str

    @field_validator("email")
    @classmethod
    def email_valid(cls, v: str) -> str:
        return v.strip().lower()


@router.post("/signup")
def signup(data: SignupRequest):
    if find_user_by_email(data.email):
        raise HTTPException(status_code=409, detail="An account with this email already exists")

    user = create_user(data.name, data.email, data.password)
    track_user_signup(user["id"], user["email"], method="email")

    # Verification temporarily disabled → activate the account and log the user
    # in immediately, with no email code (see REQUIRE_EMAIL_VERIFICATION).
    if email_free_authentication() or not REQUIRE_EMAIL_VERIFICATION:
        if not email_free_authentication():
            set_email_verified(user["id"], True)
        return {
            "message": "Signup successful",
            "verification_required": False,
            "user_id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "access_token": create_access_token(user["id"]),
            "refresh_token": create_refresh_token(user["id"]),
        }

    issue_code(user["email"], "signup")
    return {
        "message": "Verification code sent to your email",
        "verification_required": True,
        "email": user["email"],
    }


@router.post("/login")
def login(data: LoginRequest):
    user = verify_login(data.email, data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    if not email_free_authentication() and REQUIRE_EMAIL_VERIFICATION and not user.get("oauth_provider") and not user.get("email_verified"):
        # Send a fresh code so the /verify-email screen the frontend redirects to
        # always has a valid one (the signup code may have expired). issue_code is
        # rate-limited internally, so rapid retries won't spam the inbox.
        issue_code(user["email"], "signup")
        raise HTTPException(
            status_code=403,
            detail={"code": "email_not_verified", "message": "Please verify your email before logging in", "email": user["email"]},
        )

    access = create_access_token(user["id"])
    refresh = create_refresh_token(user["id"])

    # Track login event
    track_user_login(user["id"], user["email"], method="email")

    return {
        "message": "Login successful",
        "user_id": user["id"],
        "name": user["name"],
        "email": user["email"],
        "access_token": access,
        "refresh_token": refresh,
    }


class VerifyEmailRequest(BaseModel):
    email: str
    code: str

    @field_validator("email")
    @classmethod
    def email_valid(cls, v: str) -> str:
        return v.strip().lower()


class ResendCodeRequest(BaseModel):
    email: str
    purpose: str = "signup"  # 'signup' | 'password_reset'

    @field_validator("email")
    @classmethod
    def email_valid(cls, v: str) -> str:
        return v.strip().lower()

    @field_validator("purpose")
    @classmethod
    def purpose_valid(cls, v: str) -> str:
        if v not in ("signup", "password_reset"):
            raise ValueError("Invalid purpose")
        return v


@router.post("/verify-email")
def verify_email(data: VerifyEmailRequest):
    """Confirm the signup verification code and activate the account."""
    user = find_user_by_email(data.email)
    if not user:
        raise HTTPException(status_code=404, detail="Account not found")
    if user.get("email_verified"):
        raise HTTPException(status_code=400, detail="Email already verified")

    result = check_code(data.email, data.code, "signup")
    if not result.get("ok"):
        raise HTTPException(status_code=400, detail=result.get("error", "Invalid code"))

    set_email_verified(user["id"], True)
    access = create_access_token(user["id"])
    refresh = create_refresh_token(user["id"])

    return {
        "message": "Email verified",
        "user_id": user["id"],
        "name": user["name"],
        "email": user["email"],
        "access_token": access,
        "refresh_token": refresh,
    }


@router.post("/resend-code")
def resend_code(data: ResendCodeRequest):
    """Resend a signup or password-reset verification code (rate-limited)."""
    user = find_user_by_email(data.email)
    if not user:
        # Don't reveal whether the email is registered
        return {"message": "If an account exists for this email, a code has been sent"}
    if data.purpose == "signup" and user.get("email_verified"):
        raise HTTPException(status_code=400, detail="Email already verified")

    result = issue_code(data.email, data.purpose)
    if not result.get("ok") and result.get("error") == "cooldown":
        raise HTTPException(
            status_code=429,
            detail=f"Please wait {result.get('retry_after', 30)}s before requesting another code",
        )
    return {"message": "Code sent"}


class PasswordResetRequest(BaseModel):
    email: str

    @field_validator("email")
    @classmethod
    def email_valid(cls, v: str) -> str:
        return v.strip().lower()


class PasswordResetConfirm(BaseModel):
    email: str
    code: str
    new_password: str

    @field_validator("email")
    @classmethod
    def email_valid(cls, v: str) -> str:
        return v.strip().lower()

    @field_validator("new_password")
    @classmethod
    def password_valid(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters")
        return v


@router.post("/password-reset/request")
def password_reset_request(data: PasswordResetRequest):
    if email_free_authentication():
        from services.email import is_email_configured
        if not is_email_configured():
            raise HTTPException(503, "secure_password_recovery_requires_delivery_service")
    user = find_user_by_email(data.email)
    if user and not user.get("oauth_provider"):
        issue_code(data.email, "password_reset")
    # Always return the same response regardless of whether the account
    # exists, so this endpoint can't be used to enumerate registered emails.
    return {"message": "If an account exists for this email, a code has been sent"}


@router.post("/password-reset/confirm")
def password_reset_confirm(data: PasswordResetConfirm):
    user = find_user_by_email(data.email)
    if not user:
        raise HTTPException(status_code=404, detail="Account not found")

    result = check_code(data.email, data.code, "password_reset")
    if not result.get("ok"):
        raise HTTPException(status_code=400, detail=result.get("error", "Invalid code"))

    update_password(user["id"], data.new_password)
    access = create_access_token(user["id"])
    refresh = create_refresh_token(user["id"])

    return {
        "message": "Password reset successfully",
        "user_id": user["id"],
        "name": user["name"],
        "email": user["email"],
        "access_token": access,
        "refresh_token": refresh,
    }


class RefreshRequest(BaseModel):
    refresh_token: str


@router.post("/refresh")
def refresh_token(data: RefreshRequest):
    from services.tokens import rotate_refresh_token
    result = rotate_refresh_token(data.refresh_token)
    if result is None:
        raise HTTPException(status_code=401, detail="Invalid or expired refresh token")
    return result


@router.post("/logout")
def logout(data: RefreshRequest):
    # revoke refresh token
    revoke_refresh_token(data.refresh_token)
    return {"message": "Logged out"}


class ProfileUpdateRequest(BaseModel):
    user_id: int
    learning_goal: Optional[str] = None
    target_date: Optional[str] = None
    name: Optional[str] = None
    avatar: Optional[str] = None

    @field_validator("name")
    @classmethod
    def name_not_blank(cls, v):
        if v is not None and not v.strip():
            raise ValueError("Name cannot be blank")
        return v.strip() if v is not None else v


@router.get("/profile/{user_id}")
def get_profile(user_id: int = Depends(verify_user_access)):
    from services.users import find_user_by_id
    user = find_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Remove password from response
    user.pop("password", None)
    if user.get("oauth_provider") == ilm_access.PROVIDER:
        user["email"] = ""
        user.pop("oauth_provider_id", None)
    user["user_id"] = user["id"]  # Additive alias used by the mobile DTO.
    # A user must pick a name + age right after Google sign-in; until then age is null.
    user["needs_onboarding"] = user.get("age") is None
    return user


@router.post("/ilm/access", include_in_schema=False)
async def ilm_access_endpoint(request: Request, db=Depends(get_db)):
    if not ilm_access.qa_allowed(request, db):
        raise HTTPException(404, "not_found")
    data = await ilm_access.read_request(request, {"key", "mode"}, {"recovery_key", "next_recovery_key"})
    if data["mode"] == "recover" and {"recovery_key", "next_recovery_key"} <= data.keys():
        return await run_in_threadpool(
            ilm_access.recover, db, data["key"], data["recovery_key"], data["next_recovery_key"]
        )
    if data["mode"] not in ("create", "login") or "next_recovery_key" in data:
        raise HTTPException(400, "invalid_ilm_access_request")
    return await run_in_threadpool(
        ilm_access.authenticate, db, data["key"], create=data["mode"] == "create",
        recovery_key=data.get("recovery_key"),
    )


@router.post("/guest", include_in_schema=False)
async def guest_start(request: Request, db=Depends(get_db)):
    """Start learning without Google; the device keeps a random key."""
    from services import guest_accounts
    if not guest_accounts.enabled():
        raise HTTPException(404, "not_found")
    data = await ilm_access.read_request(request, {"key"})
    client = request.client.host if request.client else "unknown"
    return await run_in_threadpool(guest_accounts.start, db, data["key"], client)


@router.post("/guest/claim", include_in_schema=False)
async def guest_claim(request: Request, db=Depends(get_db),
                      auth_user_id: int = Depends(get_authenticated_user_id)):
    """After Google sign-in, keep the guest's progress on the Google account."""
    from services import guest_accounts
    if not guest_accounts.enabled():
        raise HTTPException(404, "not_found")
    data = await ilm_access.read_request(request, {"guest_refresh_token"})
    return await run_in_threadpool(
        guest_accounts.claim, db, auth_user_id, data["guest_refresh_token"])


class OnboardingRequest(BaseModel):
    user_id: int
    name: str
    age: int

    @field_validator("name")
    @classmethod
    def name_ok(cls, v: str) -> str:
        v = (v or "").strip()
        if len(v) < 2:
            raise ValueError("Name must be at least 2 characters")
        return v

    @field_validator("age")
    @classmethod
    def age_ok(cls, v: int) -> int:
        if v < 5 or v > 100:
            raise ValueError("Age must be between 5 and 100")
        return v


@router.post("/complete-onboarding")
def complete_onboarding_endpoint(
    data: OnboardingRequest,
    auth_user_id: int = Depends(get_authenticated_user_id),
):
    """Save the name + age the user picks after Google sign-in (both required)."""
    from services.users import complete_onboarding
    ensure_own_user(data.user_id, auth_user_id)
    if not complete_onboarding(data.user_id, data.name, data.age):
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "Onboarding complete", "needs_onboarding": False}


@router.post("/update-profile")
def update_profile(
    data: ProfileUpdateRequest,
    auth_user_id: int = Depends(get_authenticated_user_id),
):
    from services.users import update_user_profile
    ensure_own_user(data.user_id, auth_user_id)
    success = update_user_profile(data.user_id, data.learning_goal, data.target_date, data.name, data.avatar)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "Profile updated successfully"}


@router.get("/google-login")
async def google_login(request: Request, redirect_uri: str = None, code_challenge: str | None = None, code_challenge_method: str | None = None):
    """Generate Google OAuth 2.0 authorization URL."""
    if not is_google_oauth_enabled():
        raise HTTPException(
            status_code=503,
            detail="Google OAuth is not configured. Please set GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET environment variables."
        )
    
    if not redirect_uri:
        redirect_uri = f"{request.base_url}auth/google-callback"
    
    if code_challenge and code_challenge_method != "S256":
        raise HTTPException(400, "pkce_s256_required")
    if not code_challenge:
        from urllib.parse import urlparse
        if urlparse(redirect_uri).path == "/auth/google-callback-mobile":
            # App 1.0.2 and older start Google sign-in without PKCE and expected
            # tokens in the callback URL, which this server no longer issues.
            # They show `detail` verbatim, so tell them to update before the
            # browser opens instead of failing after the account is chosen.
            raise HTTPException(
                426,
                "ILM AI ilovasining eski versiyasi. Google Play'dan ilovani "
                "yangilab, qayta kiring. / Устаревшая версия приложения: "
                "обновите ILM AI в Google Play.",
            )
    if code_challenge:
        from urllib.parse import urlparse
        import os
        parsed = urlparse(redirect_uri)
        configured = os.getenv("MOBILE_OAUTH_REDIRECT_URI")
        origin = urlparse(str(request.base_url))
        if (parsed.path != "/auth/google-callback-mobile" or parsed.query or parsed.fragment
                or parsed.username or parsed.password
                or parsed.scheme not in {"http", "https"}
                or (configured and redirect_uri != configured)
                or (not configured and parsed.netloc != origin.netloc)
                or (parsed.scheme == "http" and parsed.hostname not in {"localhost", "127.0.0.1", "::1"})):
            raise HTTPException(400, "invalid_mobile_redirect_uri")
    auth_url, state = await get_google_auth_url(request, redirect_uri, code_challenge)
    return {"auth_url": auth_url, "state": state, "mobile_auth_version": 2}


@router.get("/mobile/config")
def mobile_auth_config():
    import os
    return {"mobile_auth_version":2,"pkce_method":"S256","code_exchange_path":"/auth/mobile/exchange",
            "redirect_uri":os.getenv("MOBILE_OAUTH_REDIRECT_URI"),
            "google_configured":is_google_oauth_enabled()}


@router.get("/google-callback")
async def google_callback(code: str, state: str, request: Request, redirect_uri: str = None):
    """
    Handle Google OAuth callback. Exchanges code for user info and tokens.

    The redirect_uri used here MUST exactly match the one used when the
    authorization URL was generated (/auth/google-login), or Google's token
    exchange fails with redirect_uri_mismatch. The web frontend calls this
    endpoint with its own origin as `redirect_uri` (since that's what it
    passed to /auth/google-login) — use it when provided instead of always
    recomputing the backend's own origin, which only happened to work when
    frontend and backend shared a domain in local dev.
    """
    if not is_google_oauth_enabled():
        raise HTTPException(
            status_code=503,
            detail="Google OAuth is not configured. Please set GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET environment variables."
        )

    if not redirect_uri:
        redirect_uri = f"{request.base_url}auth/google-callback"
    result = await handle_google_callback(request, redirect_uri)

    # Track login/signup event for OAuth
    if result.get("user_id"):
        track_user_login(result["user_id"], result["email"], method="google")

    return result


@router.get("/google-callback-mobile")
async def google_callback_mobile(request: Request, code: str | None = None,
                                 state: str | None = None, error: str | None = None):
    """
    Handle Google OAuth callback for the mobile app.

    The mobile app opens the auth URL in an in-app browser
    (expo-web-browser's openAuthSessionAsync) and waits for a redirect to the
    `ilmai://auth/callback` deep link to detect success. Unlike /google-callback
    (used by the web frontend), this endpoint must issue an HTTP redirect —
    returning JSON here would leave the in-app browser stuck on a blank page.
    """
    if state and state.startswith("del_"):
        from routers.account_deletion import google_deletion_callback_response
        return await google_deletion_callback_response(state, code, error)
    if not is_google_oauth_enabled():
        raise HTTPException(
            status_code=503,
            detail="Google OAuth is not configured. Please set GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET environment variables."
        )

    try:
        from services.mobile_oauth import mobile_redirect_for_state
        redirect_uri = mobile_redirect_for_state(state)
        if error or not code:
            from services.mobile_oauth import consume_state
            consume_state(state, redirect_uri)
            raise HTTPException(400, "oauth_cancelled")
        result = await handle_google_callback(request, redirect_uri, mobile=True)
    except HTTPException as exc:
        from urllib.parse import urlencode
        reason = "cancelled" if exc.detail == "oauth_cancelled" else "oauth_failed"
        query = urlencode({"error": reason, "state": state})
    else:
        from urllib.parse import urlencode
        query = urlencode({"code": result["code"], "state": state})
    from services.deployment_config import mobile_app_scheme
    return RedirectResponse(url=f"{mobile_app_scheme()}://auth/callback?{query}")


class MobileExchangeRequest(BaseModel):
    code: str
    code_verifier: str


@router.post("/mobile/exchange")
def mobile_exchange(data: MobileExchangeRequest):
    from services.mobile_oauth import exchange_grant
    return exchange_grant(data.code, data.code_verifier)
