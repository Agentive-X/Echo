"""
Encryption at rest for connector credentials (OAuth tokens, CMS app passwords).

Values are stored as ``enc:v1:<fernet token>``. Values without the prefix are
legacy plaintext written before encryption existed; they are returned as-is so
existing connections keep working and are re-encrypted on their next save.
"""
from __future__ import annotations

from cryptography.fernet import Fernet, InvalidToken

PREFIX = "enc:v1:"


class CredentialVaultError(RuntimeError):
    """Raised when credentials cannot be encrypted or decrypted."""


def _fernet(key: str | None = None) -> Fernet:
    if key is None:
        from backend.config import settings
        key = settings.CREDENTIALS_ENCRYPTION_KEY
    if not key:
        raise CredentialVaultError(
            "CREDENTIALS_ENCRYPTION_KEY is not configured; refusing to store connector credentials."
        )
    try:
        return Fernet(key.encode())
    except (ValueError, TypeError) as exc:
        raise CredentialVaultError("CREDENTIALS_ENCRYPTION_KEY is not a valid Fernet key.") from exc


def is_encrypted(value: object) -> bool:
    return isinstance(value, str) and value.startswith(PREFIX)


def encrypt(value: str, key: str | None = None) -> str:
    if not value:
        return value
    if is_encrypted(value):
        return value
    return PREFIX + _fernet(key).encrypt(value.encode()).decode()


def decrypt(value: str, key: str | None = None) -> str:
    if not is_encrypted(value):
        return value
    try:
        return _fernet(key).decrypt(value[len(PREFIX):].encode()).decode()
    except InvalidToken as exc:
        raise CredentialVaultError("Stored credential could not be decrypted with the configured key.") from exc


def encrypt_fields(data: dict, fields: tuple[str, ...], key: str | None = None) -> dict:
    out = dict(data)
    for field in fields:
        if isinstance(out.get(field), str):
            out[field] = encrypt(out[field], key)
    return out


def decrypt_fields(data: dict, fields: tuple[str, ...], key: str | None = None) -> dict:
    out = dict(data)
    for field in fields:
        if isinstance(out.get(field), str):
            out[field] = decrypt(out[field], key)
    return out
