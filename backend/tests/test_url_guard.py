import asyncio
from unittest.mock import patch

import pytest

from backend.services import url_guard
from backend.services.url_guard import UnsafeURLError, assert_public_http_url


def resolving_to(*addresses):
    return patch.object(url_guard.socket, "getaddrinfo", return_value=[(2, 1, 6, "", (a, 443)) for a in addresses])


@pytest.mark.parametrize("address", ["127.0.0.1", "10.0.0.5", "192.168.1.10", "169.254.169.254", "::1", "fd00::1", "::ffff:127.0.0.1"])
def test_private_and_metadata_addresses_are_rejected(address):
    with resolving_to(address):
        with pytest.raises(UnsafeURLError, match="private"):
            assert_public_http_url("https://blog.example.com")


def test_public_address_is_allowed():
    with resolving_to("93.184.216.34"):
        assert assert_public_http_url(" https://blog.example.com ") == "https://blog.example.com"


def test_any_private_answer_rejects_mixed_resolution():
    with resolving_to("93.184.216.34", "10.0.0.1"):
        with pytest.raises(UnsafeURLError):
            assert_public_http_url("https://blog.example.com")


@pytest.mark.parametrize("url", ["ftp://example.com", "file:///etc/passwd", "https://user:pw@example.com", "https://", "not a url"])
def test_bad_schemes_and_shapes_are_rejected(url):
    with resolving_to("93.184.216.34"):
        with pytest.raises(UnsafeURLError):
            assert_public_http_url(url)


def test_https_required_for_wordpress():
    with resolving_to("93.184.216.34"):
        with pytest.raises(UnsafeURLError, match="https"):
            assert_public_http_url("http://blog.example.com", require_https=True)


def test_wordpress_test_connection_blocks_internal_targets():
    from backend.services.blog import cms_publishing_service as cms

    with resolving_to("169.254.169.254"), patch.object(cms.httpx, "AsyncClient") as client:
        result = asyncio.run(cms.test_connection("https://metadata.internal", "u", "p"))
    assert result["ok"] is False
    client.assert_not_called()
