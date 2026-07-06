"""Password hashing helpers — used by vendor auth (Story 8)."""
from werkzeug.security import generate_password_hash, check_password_hash


def hash_password(plain_password: str) -> str:
    """Securely hash a password before storing it in the DB."""
    return generate_password_hash(plain_password)


def verify_password(plain_password: str, password_hash: str) -> bool:
    """Check a login attempt against the stored hash."""
    return check_password_hash(password_hash, plain_password)
