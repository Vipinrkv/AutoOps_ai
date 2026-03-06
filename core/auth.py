# core/auth.py

import hashlib
import hmac


# -------------------------
# Password Hashing
# -------------------------

def hash_password(password: str) -> str:
    """
    Returns a SHA-256 hash of the password.
    """
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def verify_password(password: str, password_hash: str) -> bool:
    """
    Securely compares password with stored hash.
    """
    computed_hash = hash_password(password)
    return hmac.compare_digest(computed_hash, password_hash)
