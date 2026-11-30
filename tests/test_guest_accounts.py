"""Guest start, claim-on-Google and the AI gate for guests."""
from secrets import token_urlsafe

import pytest
from fastapi.testclient import TestClient

from services import guest_accounts, tokens
from services.models import User
from test_deletion_reauth import owned, setup  # noqa: F401


@pytest.fixture
def guest_client(owned, monkeypatch):  # noqa: F811
    client, factory, *_ = owned
    monkeypatch.setenv("GUEST_ACCOUNTS_ENABLED", "true")
    guest_accounts._creates.clear()
    with TestClient(client.app, client=("203.0.113.7", 5001)) as c:
        yield c, factory


def new_key():
    return "ilm1_" + token_urlsafe(32)


def google_user(factory, *, xp=0, sub=None):
    with factory() as db:
        user = User(name="Google Name", email=f"g{token_urlsafe(6)}@example.com",
                    oauth_provider="google", oauth_provider_id=sub or token_urlsafe(8),
                    email_verified=True, xp_total=xp)
        db.add(user)
        db.commit()
        return user.id, user.email, user.oauth_provider_id


def test_guest_is_disabled_unless_enabled(owned, monkeypatch):  # noqa: F811
    client, *_ = owned
    monkeypatch.delenv("GUEST_ACCOUNTS_ENABLED", raising=False)
    assert client.post("/auth/guest", json={"key": new_key()}).status_code == 404


def test_guest_start_creates_once_and_signs_the_same_device_back_in(guest_client):
    client, factory = guest_client
    key = new_key()
    first = client.post("/auth/guest", json={"key": key})
    assert first.status_code == 200 and key not in first.text
    again = client.post("/auth/guest", json={"key": key}).json()
    assert again["user_id"] == first.json()["user_id"]
    assert first.json()["needs_onboarding"] is True and first.json()["email"] == ""
    assert client.post("/auth/guest", json={"key": "not-a-key"}).status_code == 400


def test_guest_creation_is_rate_limited_per_client(guest_client):
    client, _ = guest_client
    for _ in range(guest_accounts.CREATES_PER_HOUR):
        assert client.post("/auth/guest", json={"key": new_key()}).status_code == 200
    assert client.post("/auth/guest", json={"key": new_key()}).status_code == 429


def test_claim_keeps_guest_progress_on_a_fresh_google_account(guest_client):
    client, factory = guest_client
    guest = client.post("/auth/guest", json={"key": new_key()}).json()
    gid = guest["user_id"]
    with factory() as db:
        row = db.get(User, gid)
        row.xp_total, row.age, row.name = 120, 13, "Ali"
        db.commit()
    uid, email, sub = google_user(factory)
    headers = {"Authorization": "Bearer " + tokens.create_access_token(uid)}
    claimed = client.post("/auth/guest/claim", headers=headers,
                          json={"guest_refresh_token": guest["refresh_token"]})
    assert claimed.status_code == 200, claimed.text
    body = claimed.json()
    assert body["claimed"] is True and body["user_id"] == gid and body["email"] == email
    with factory() as db:
        row = db.get(User, gid)
        assert (row.oauth_provider, row.oauth_provider_id, row.email) == ("google", sub, email)
        assert row.xp_total == 120 and row.name == "Ali"
        assert db.get(User, uid) is None
    # The old guest session no longer works; the new Google session does.
    assert client.post("/auth/refresh", json={"refresh_token": guest["refresh_token"]}).status_code == 401
    new_headers = {"Authorization": "Bearer " + body["access_token"]}
    assert client.get(f"/auth/profile/{gid}", headers=new_headers).json()["xp_total"] == 120


def test_claim_never_merges_into_a_google_account_with_progress(guest_client):
    client, factory = guest_client
    guest = client.post("/auth/guest", json={"key": new_key()}).json()
    uid, *_ = google_user(factory, xp=300)
    headers = {"Authorization": "Bearer " + tokens.create_access_token(uid)}
    result = client.post("/auth/guest/claim", headers=headers,
                         json={"guest_refresh_token": guest["refresh_token"]}).json()
    assert result == {"claimed": False, "reason": "google_account_has_progress"}
    with factory() as db:
        assert db.get(User, uid).xp_total == 300
        assert db.get(User, guest["user_id"]).oauth_provider == "ilm_access_key"


def test_claim_rejects_bad_inputs(guest_client):
    client, factory = guest_client
    uid, *_ = google_user(factory)
    headers = {"Authorization": "Bearer " + tokens.create_access_token(uid)}
    assert client.post("/auth/guest/claim", headers=headers,
                       json={"guest_refresh_token": "ref_nope"}).status_code == 401
    assert client.post("/auth/guest/claim", json={"guest_refresh_token": "x"}).status_code in (401, 403)
    other, *_ = google_user(factory)
    with factory() as db:
        refresh = tokens.stage_refresh_token(db, other)
        db.commit()
    assert client.post("/auth/guest/claim", headers=headers,
                       json={"guest_refresh_token": refresh}).status_code == 400


def test_guest_cannot_use_ai_chat_but_signed_in_users_are_not_blocked(guest_client):
    import asyncio
    from fastapi import HTTPException
    from routers import beta_mobile
    client, factory = guest_client
    guest = client.post("/auth/guest", json={"key": new_key()}).json()
    uid, *_ = google_user(factory)
    with factory() as db:
        with pytest.raises(HTTPException) as blocked:
            asyncio.run(beta_mobile._require_signed_in(db, guest["user_id"]))
        assert blocked.value.status_code == 403
        assert blocked.value.detail == "login_required_for_ai"
        assert asyncio.run(beta_mobile._require_signed_in(db, uid)) is None
        assert asyncio.run(beta_mobile._is_guest(db, guest["user_id"])) is True


def test_ai_gate_is_off_while_guest_mode_is_disabled(guest_client, monkeypatch):
    import asyncio
    from routers import beta_mobile
    client, factory = guest_client
    guest = client.post("/auth/guest", json={"key": new_key()}).json()
    monkeypatch.delenv("GUEST_ACCOUNTS_ENABLED")
    with factory() as db:
        assert asyncio.run(beta_mobile._is_guest(db, guest["user_id"])) is False
