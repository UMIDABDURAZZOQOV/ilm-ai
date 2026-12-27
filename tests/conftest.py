"""Shared test isolation: ai_router keeps module-level breakers and counters
that must never leak between tests."""
import pytest

from services import ai_router


@pytest.fixture(autouse=True)
def _reset_ai_router_state():
    ai_router.reset_state()
    yield
    ai_router.reset_state()
