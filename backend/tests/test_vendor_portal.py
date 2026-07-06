"""Unit tests for vendor portal (Member 5). Run: pytest backend/tests"""
from utils.auth import hash_password, verify_password


def test_password_hash_roundtrip():
    """A hashed password should verify correctly and reject wrong ones."""
    h = hash_password("secret123")
    assert verify_password("secret123", h) is True
    assert verify_password("wrongpass", h) is False


def test_required_meal_fields_defined():
    """Guard: macro fields must stay mandatory (Story 5 acceptance criteria)."""
    from routes.vendor_portal import REQUIRED_MEAL_FIELDS
    for field in ("base_protein_g", "base_carbs_g", "base_fats_g", "base_calories"):
        assert field in REQUIRED_MEAL_FIELDS

# TODO: add API integration tests once models/db.py connection is wired
