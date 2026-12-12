"""
Guard for server-side requests to user-supplied URLs (SSRF protection).

Allows only http(s) URLs whose host resolves exclusively to public IP
addresses. Resolution happens at check time; DNS rebinding between the check
and the request is not fully prevented.
"""
from __future__ import annotations

import ipaddress
import socket
from urllib.parse import urlsplit


class UnsafeURLError(ValueError):
    """The URL is malformed or points at a non-public address."""


def _is_public(address: str) -> bool:
    ip = ipaddress.ip_address(address)
    if isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped:
        ip = ip.ipv4_mapped
    return ip.is_global and not ip.is_multicast


def assert_public_http_url(url: str, *, require_https: bool = False) -> str:
    try:
        parts = urlsplit(url.strip())
        port = parts.port
    except ValueError as exc:
        raise UnsafeURLError("The URL is not valid.") from exc
    allowed = {"https"} if require_https else {"http", "https"}
    if parts.scheme.lower() not in allowed:
        raise UnsafeURLError(f"Only {' or '.join(sorted(allowed))} URLs are allowed.")
    if not parts.hostname or parts.username or parts.password:
        raise UnsafeURLError("The URL must have a host and no embedded credentials.")
    try:
        infos = socket.getaddrinfo(parts.hostname, port or (443 if parts.scheme == "https" else 80), proto=socket.IPPROTO_TCP)
    except socket.gaierror as exc:
        raise UnsafeURLError("The site's host name could not be resolved.") from exc
    addresses = {info[4][0] for info in infos}
    if not addresses or not all(_is_public(a) for a in addresses):
        raise UnsafeURLError("The URL points to a private, local or reserved network address.")
    return url.strip()
