"""Duolingo-style guest start: learn first, sign in with Google later.

A guest is an ordinary device-key account (services/ilm_access, provider
``ilm_access_key``): the phone generates a 32-byte key, the server only stores
its digest as the account alias. When the guest later signs in with Google,
``claim`` moves that fresh Google identity onto the guest row, so lessons, XP
and streaks made as a guest are kept. A Google account that already has its
own progress is never merged: the user simply continues with that account.

Guests do not get the AI tutor (provider quota and age checks stay with real
accounts); routers check ``is_guest`` and answer ``login_required_for_ai``.
"""

import os
import threading
import time

from fastapi import HTTPException
from sqlalchemy import delete, inspect, select, text

from services import ilm_access, tokens
from services.account_ownership import ANSWER_TABLES, DIRECT_OWNERS
from services.models import RefreshToken, User

GOOGLE = "google"
CREATES_PER_HOUR = 10
# Rows a brand-new Google sign-in may already have; anything else is progress.
SIGN_IN_ONLY = {"refresh_tokens", "mobile_login_grants", "llm_logs", "user_study_preferences"}

_create_lock = threading.Lock()
_creates: dict[str, list[float]] = {}


def enabled(env=None) -> bool:
    env = os.environ if env is None else env
    return env.get("GUEST_ACCOUNTS_ENABLED") == "true"


def is_guest(db, user_id: int) -> bool:
    provider = db.scalar(select(User.oauth_provider).where(User.id == user_id))
    return provider == ilm_access.PROVIDER


def _allow_create(client: str, now: float) -> bool:
    with _create_lock:
        for key in list(_creates):
            _creates[key] = [t for t in _creates[key] if t > now - 3600]
            if not _creates[key]:
                del _creates[key]
        recent = _creates.setdefault(client, [])
        if len(recent) >= CREATES_PER_HOUR or len(_creates) > 10000:
            return False
        recent.append(now)
        return True


def start(db, key: str, client: str, now: float | None = None):
    """Create the guest on first use, or sign the same device back in."""
    identity = ilm_access.alias_for_key(key)
    if identity is None:
        raise HTTPException(400, "invalid_guest_key")
    exists = db.scalar(select(User.id).where(User.email == identity)) is not None
    if not exists and not _allow_create(client, time.monotonic() if now is None else now):
        raise HTTPException(429, "guest_rate_limited")
    return ilm_access.authenticate(db, key, create=not exists)


def _has_progress(db, user: User) -> bool:
    if (user.xp_total or 0) > 0 or (user.streak_days or 0) > 0:
        return True
    tables = {name for name in DIRECT_OWNERS if name not in SIGN_IN_ONLY}
    existing = set(inspect(db.connection()).get_table_names())
    for table in sorted(tables & existing):
        for column in DIRECT_OWNERS[table]:
            found = db.execute(
                text(f'SELECT 1 FROM "{table}" WHERE "{column}" = :uid LIMIT 1'), {"uid": user.id}
            ).first()
            if found:
                return True
    for table in sorted(set(ANSWER_TABLES) & existing):
        columns = {c["name"] for c in inspect(db.connection()).get_columns(table)}
        if "user_id" in columns and db.execute(
            text(f'SELECT 1 FROM "{table}" WHERE "user_id" = :uid LIMIT 1'), {"uid": user.id}
        ).first():
            return True
    return False


def claim(db, google_user_id: int, guest_refresh_token: str):
    """Keep guest progress by giving the guest row a fresh Google identity."""
    guest_id = tokens.verify_refresh_token(guest_refresh_token)
    if guest_id is None:
        raise HTTPException(401, "invalid_guest_session")
    if guest_id == google_user_id:
        raise HTTPException(409, "already_claimed")
    guest = db.scalar(select(User).where(User.id == guest_id).with_for_update())
    google = db.scalar(select(User).where(User.id == google_user_id).with_for_update())
    if guest is None or guest.oauth_provider != ilm_access.PROVIDER:
        raise HTTPException(400, "not_a_guest_account")
    if google is None or google.oauth_provider != GOOGLE or not google.oauth_provider_id:
        raise HTTPException(400, "google_account_required")
    if _has_progress(db, google):
        # Never merge two learning histories; the Google account stays as it is.
        return {"claimed": False, "reason": "google_account_has_progress"}

    email, provider_id = google.email, google.oauth_provider_id
    picture, verified = google.profile_picture, google.email_verified
    existing = set(inspect(db.connection()).get_table_names())
    for table in sorted(SIGN_IN_ONLY & existing):
        for column in DIRECT_OWNERS.get(table, ("user_id",)):
            db.execute(text(f'DELETE FROM "{table}" WHERE "{column}" = :uid'), {"uid": google.id})
    db.delete(google)
    db.flush()  # free the unique email before the guest takes it

    guest.email = email
    guest.oauth_provider = GOOGLE
    guest.oauth_provider_id = provider_id
    guest.email_verified = bool(verified)
    if picture and not guest.profile_picture:
        guest.profile_picture = picture
    db.execute(delete(RefreshToken).where(RefreshToken.user_id == guest.id))
    db.flush()
    session = {
        "claimed": True,
        "user_id": guest.id,
        "name": guest.name,
        "email": email,
        "needs_onboarding": guest.age is None,
        "access_token": tokens.create_access_token(guest.id),
        "refresh_token": tokens.stage_refresh_token(db, guest.id),
    }
    db.commit()
    return session
