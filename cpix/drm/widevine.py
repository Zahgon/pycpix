"""
Functions for manipulating Widevine DRM
"""
from Crypto.Cipher import AES
from Crypto.Hash import SHA1
from Crypto.Util.Padding import pad
from base64 import b16decode, b64decode, b64encode
import requests
import json
from uuid import UUID
from .widevine_pb2 import WidevineCencHeader
from construct.core import (
    Prefixed,
    Struct,
    Const,
    Int8ub,
    Int24ub,
    Int32ub,
    Bytes,
    GreedyBytes,
    PrefixedArray,
    Default,
    If,
    this,
)


WIDEVINE_SYSTEM_ID = UUID("edef8ba9-79d6-4ace-a3c8-27dcd51d21ed")

# Construct for a Widevine PSSH box
PSSH_BOX = Prefixed(
    Int32ub,
    Struct(
        "type" / Const(b"pssh"),
        "version" / Default(Int8ub, 1),
        "flags" / Const(0, Int24ub),
        "system_id" / Const(WIDEVINE_SYSTEM_ID.bytes, Bytes(16)),
        "key_ids" / If(this.version == 1, PrefixedArray(Int32ub, Bytes(16))),
        "data" / Prefixed(Int32ub, GreedyBytes),
    ),
    includelength=True,
)

VALID_TRACKS = ["AUDIO", "SD", "HD", "UHD1", "UHD2"]
PROTECTION_SCHEME = {
    "cenc": 1667591779,
    "cens": 1667591795,
    "cbc1": 1667392305,
    "cbcs": 1667392371,
}


def sign_request(request, key, iv):
    """
    Sign request
    Returns base64 signature
    """
    pass


def get_keys(
    content_id, url, tracks, policy, signer, signer_key=None, signer_iv=None
):
    """
    Get keys from widevine key server
    """
    pass


def generate_widevine_data(
    key_ids=None, provider=None, content_id=None, protection_scheme=None
):
    """
    Generate basic Widevine PSSH data

    Following Widevine requirements must have either a list a key IDs or a
    content ID
    """
    pass


def generate_pssh(
    key_ids=None,
    provider=None,
    content_id=None,
    version=1,
    protection_scheme=None,
):
    """
    Generate basic Widevine PSSH box

    Defaults to creating version 1 PSSH box, with key IDs listed
    """
    pass
