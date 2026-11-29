"""Exact redirect, cancellation and PKCE contract without live Google credentials."""

from urllib.parse import parse_qs, urlparse

from routers import auth
from services import mobile_oauth
pytest_plugins = ["test_release_hardening"]


def test_reverse_proxy_callback_keeps_original_https_redirect(setup, monkeypatch):
    client, _ = setup
    original = "https://testserver/auth/google-callback-mobile"
    mobile_oauth.save_state("proxy-state", original, "a" * 43)
    monkeypatch.setattr(auth, "is_google_oauth_enabled", lambda: True)

    async def exchange(request, redirect_uri, mobile=False):
        assert str(request.base_url) == "http://testserver/"
        assert redirect_uri == original
        assert mobile_oauth.consume_state("proxy-state", redirect_uri) == "a" * 43
        return {"code": "single-use-grant"}

    monkeypatch.setattr(auth, "handle_google_callback", exchange)
    result = client.get("/auth/google-callback-mobile?code=code&state=proxy-state",
                        follow_redirects=False)
    query = parse_qs(urlparse(result.headers["location"]).query)
    assert query == {"code": ["single-use-grant"], "state": ["proxy-state"]}


def test_google_consent_cancel_is_distinct_and_consumes_state(setup, monkeypatch):
    client, _ = setup
    mobile_oauth.save_state("cancel-state", "https://testserver/auth/google-callback-mobile", "a" * 43)
    monkeypatch.setattr(auth, "is_google_oauth_enabled", lambda: True)
    response = client.get("/auth/google-callback-mobile?error=access_denied&state=cancel-state",
                          follow_redirects=False)
    assert "error=cancelled" in response.headers["location"]
    response = client.get("/auth/google-callback-mobile?error=access_denied&state=cancel-state",
                          follow_redirects=False)
    assert "error=oauth_failed" in response.headers["location"]


def test_old_app_without_pkce_is_told_to_update_before_the_browser_opens(setup, monkeypatch):
    client, _ = setup
    monkeypatch.setattr(auth, "is_google_oauth_enabled", lambda: True)
    response = client.get(
        "/auth/google-login?redirect_uri=https://testserver/auth/google-callback-mobile")
    assert response.status_code == 426
    assert "Google Play" in response.json()["detail"]


def test_web_login_without_pkce_is_unchanged(setup, monkeypatch):
    client, _ = setup
    monkeypatch.setattr(auth, "is_google_oauth_enabled", lambda: True)

    async def auth_url(request, redirect_uri, challenge=None):
        assert challenge is None and redirect_uri.endswith("/auth/google-callback")
        return "https://accounts.google.com/o/oauth2/auth?x=1", "web-state"

    monkeypatch.setattr(auth, "get_google_auth_url", auth_url)
    response = client.get("/auth/google-login?redirect_uri=https://site.example/auth/google-callback")
    assert response.status_code == 200 and response.json()["state"] == "web-state"


def test_mobile_redirect_configuration_is_public_but_credentials_are_not(setup, monkeypatch):
    client, _ = setup
    monkeypatch.setenv("MOBILE_OAUTH_REDIRECT_URI", "https://staging.example.test/auth/google-callback-mobile")
    response = client.get("/auth/mobile/config")
    assert response.status_code == 200
    assert response.json()["redirect_uri"].startswith("https://staging.example.test/")
    assert not {"client_secret", "access_token", "refresh_token"}.intersection(response.json())


def test_pending_staging_does_not_enable_login_or_exchange(setup, monkeypatch):
    client, _ = setup
    monkeypatch.setenv("DEPLOYMENT_STAGE", "staging")
    monkeypatch.setenv("STAGING_AUTH_SETUP_PENDING", "true")
    monkeypatch.setattr(auth, "is_google_oauth_enabled", lambda: False)
    assert client.get("/auth/mobile/config").json()["google_configured"] is False
    assert client.get("/auth/google-login").status_code == 503
    assert client.post("/auth/mobile/exchange", json={
        "code": "not-issued", "code_verifier": "a" * 43,
    }).status_code in {400, 422}


def test_staging_callback_targets_separate_app_without_tokens(setup, monkeypatch):
    client, _ = setup
    monkeypatch.setenv('DEPLOYMENT_STAGE', 'staging')
    monkeypatch.setenv('MOBILE_RELEASE_APP_SCHEME', 'ilmai-staging')
    mobile_oauth.save_state('staging-state', 'https://testserver/auth/google-callback-mobile', 'a' * 43)
    monkeypatch.setattr(auth, 'is_google_oauth_enabled', lambda: True)

    async def exchange(request, redirect_uri, mobile=False):
        assert mobile_oauth.consume_state('staging-state', redirect_uri) == 'a' * 43
        return {'code': 'one-use-staging-grant'}

    monkeypatch.setattr(auth, 'handle_google_callback', exchange)
    response = client.get('/auth/google-callback-mobile?code=code&state=staging-state',
                          follow_redirects=False)
    uri = urlparse(response.headers['location'])
    assert uri.scheme == 'ilmai-staging' and uri.netloc == 'auth' and uri.path == '/callback'
    assert set(parse_qs(uri.query)) == {'code', 'state'}
