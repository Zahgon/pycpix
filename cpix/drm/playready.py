"""
Functions for manipulating Playready DRM
"""
from base64 import b16decode, b16encode, b64decode, b64encode
import uuid
from Crypto.Hash import SHA256
from Crypto.Cipher import AES
from construct.core import Prefixed, Struct, Const, Int8ub, Int24ub, Int32ub, \
    Bytes, GreedyBytes, PrefixedArray, Default, If, this
from lxml import etree


PLAYREADY_SYSTEM_ID = uuid.UUID("9a04f079-9840-4286-ab92-e65be0885f95")

# Construct for a Playready PSSH box
pssh_box = Prefixed(
    Int32ub,
    Struct(
        "type" / Const(b"pssh"),
        "version" / Default(Int8ub, 1),
        "flags" / Const(0, Int24ub),
        "system_id" / Const(PLAYREADY_SYSTEM_ID.bytes, Bytes(16)),
        "key_ids" / If(this.version == 1, PrefixedArray(Int32ub, Bytes(16))),
        "data" / Prefixed(Int32ub, GreedyBytes)
    ),
    includelength=True
)


def generate_content_key(key_id, key_seed):
    """
    Generate content key from key ID
    """
    pass


def checksum(kid, cek):
    """
    Generate playready key checksum

    From
    https://docs.microsoft.com/en-gb/playready/specifications/playready-header-specification#keychecksum

    For an ALGID value set to “AESCTR”, the 16-byte Key ID is encrypted with a
    16-byte AES content key using ECB mode. The first 8 bytes of the buffer is
    extracted and base64 encoded.
    """
    pass


def generate_wrmheader(keys, url, algorithm="AESCTR", use_checksum=True):
    """
    Generate Playready header 4.2 or 4.3 depending on the encryption algorithm
    specified
    """
    pass


def generate_playready_object(wrmheader):
    """
    Generate a playready object from a wrmheader
    """
    pass


def generate_pssh(keys, url, algorithm="AESCTR", use_checksum=True, version=1):
    """
    Generate a PSSH box including Playready header

    Defaults to version 1 with key IDs listed
    """
    pass
