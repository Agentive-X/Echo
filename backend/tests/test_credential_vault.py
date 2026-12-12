import base64
import json
from unittest.mock import MagicMock, patch

import pytest
from cryptography.fernet import Fernet

from backend.services import credential_vault
from backend.services.credential_vault import CredentialVaultError

KEY = Fernet.generate_key().decode()


@pytest.fixture
def configured_key():
    with patch("backend.config.settings.CREDENTIALS_ENCRYPTION_KEY", KEY):
        yield


def test_round_trip_and_prefix():
    token = credential_vault.encrypt("ya29.secret-token", KEY)
    assert token.startswith("enc:v1:")
    assert "secret-token" not in token
    assert credential_vault.decrypt(token, KEY) == "ya29.secret-token"


def test_encrypt_is_idempotent_and_skips_empty():
    token = credential_vault.encrypt("abc", KEY)
    assert credential_vault.encrypt(token, KEY) == token
    assert credential_vault.encrypt("", KEY) == ""


def test_legacy_plaintext_is_returned_unchanged():
    assert credential_vault.decrypt("legacy-plain-token", KEY) == "legacy-plain-token"


def test_missing_key_refuses_to_store():
    with patch("backend.config.settings.CREDENTIALS_ENCRYPTION_KEY", None):
        with pytest.raises(CredentialVaultError):
            credential_vault.encrypt("secret")


def test_wrong_key_fails_loudly():
    token = credential_vault.encrypt("secret", KEY)
    with pytest.raises(CredentialVaultError):
        credential_vault.decrypt(token, Fernet.generate_key().decode())


def test_field_helpers_only_touch_named_fields():
    data = {"access_token": "a", "refresh_token": "r", "uid": "u1"}
    enc = credential_vault.encrypt_fields(data, ("access_token", "refresh_token"), KEY)
    assert enc["uid"] == "u1"
    assert credential_vault.is_encrypted(enc["access_token"])
    assert credential_vault.decrypt_fields(enc, ("access_token", "refresh_token"), KEY) == data


def test_ga4_tokens_are_encrypted_in_firestore(configured_key):
    from backend.services import ga4_service

    db = MagicMock()
    with patch("backend.services.firebase_service.get_db", return_value=db):
        ga4_service.save_tokens("p1", "u1", {"access_token": "at", "refresh_token": "rt"})
    stored = db.collection.return_value.document.return_value.set.call_args.args[0]
    assert credential_vault.is_encrypted(stored["access_token"])
    assert credential_vault.is_encrypted(stored["refresh_token"])

    doc = MagicMock(exists=True)
    doc.to_dict.return_value = stored
    db.collection.return_value.document.return_value.get.return_value = doc
    with patch("backend.services.firebase_service.get_db", return_value=db):
        tokens = ga4_service.get_tokens("p1", "u1")
    assert tokens["access_token"] == "at" and tokens["refresh_token"] == "rt"


def test_wordpress_credentials_encrypted_and_legacy_readable(configured_key):
    from backend.services.blog import cms_publishing_service as cms

    db = MagicMock()
    with patch("backend.services.firebase_service.get_db", return_value=db):
        result = cms.save_connection("p1", "https://blog.example.com/", "editor", "app pass word")
    stored = db.collection.return_value.document.return_value.set.call_args.args[0]
    assert "credentials_encoded" not in stored
    assert "credentials_encrypted" not in result
    assert "app pass word" not in stored["credentials_encrypted"]
    assert cms._read_credentials(stored)["app_password"] == "app pass word"

    legacy = base64.b64encode(json.dumps({"site_url": "s", "username": "u", "app_password": "old"}).encode()).decode()
    assert cms._read_credentials({"credentials_encoded": legacy})["app_password"] == "old"
