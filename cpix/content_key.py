"""
Content key classes
"""
from . import etree, uuid, b64decode, BinasciiError, NSMAP, PSKC, ENC, \
    CONTENT_KEY_WRAPPING_ALGORITHM
from .base import CPIXComparableBase, CPIXListBase


class ContentKeyList(CPIXListBase):
    """List of ContentKeys"""

    def check(self, value):
        pass

    def element(self):
        pass

    @staticmethod
    def parse(xml):
        """
        Parse and return new ContentKeyList
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        new_content_key_list = ContentKeyList()

        for element in xml.getchildren():
            tag = etree.QName(element.tag).localname
            if tag == "ContentKey":
                new_content_key_list.append(ContentKey.parse(element))

        return new_content_key_list


class ContentKey(CPIXComparableBase):
    """
    ContentKey element
    Has required attribute:
        kid: key ID
    And child element:
        Data: data element containing content encryption key
    """

    def __init__(self, kid, cek=None, common_encryption_scheme=None,
                 explicit_iv=None, value_mac=None):
        self._kid = None
        self._cek = None
        self._common_encryption_scheme = None
        self._explicit_iv = None
        self._value_mac = None
        self.kid = kid
        self.cek = cek
        self.common_encryption_scheme = common_encryption_scheme
        self.explicit_iv = explicit_iv
        self.value_mac = value_mac

    @property
    def kid(self):
        pass

    @kid.setter
    def kid(self, kid):
        pass

    @property
    def cek(self):
        pass

    @cek.setter
    def cek(self, cek):
        pass

    @property
    def common_encryption_scheme(self):
        pass

    @common_encryption_scheme.setter
    def common_encryption_scheme(self, common_encryption_scheme):
        pass

    @property
    def explicit_iv(self):
        pass

    @explicit_iv.setter
    def explicit_iv(self, explicit_iv):
        pass

    @property
    def value_mac(self):
        pass

    @value_mac.setter
    def value_mac(self, value_mac):
        pass

    def element(self):
        """Returns XML element"""
        pass

    @staticmethod
    def parse(xml):
        """
        Parse XML and return ContentKey
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        kid = xml.attrib["kid"]

        cek = None
        value_mac = None

        if xml.find(
            "**/{{{pskc}}}EncryptedValue".format(pskc=PSKC)
        ) is not None:
            cek = xml.find(
                ".//{{{enc}}}CipherValue".format(enc=ENC)
            ).text
            value_mac = xml.find(
                ".//{{{pskc}}}ValueMAC".format(pskc=PSKC)
            ).text
        else:
            cek_elem = xml.find("**/{{{pskc}}}PlainValue".format(pskc=PSKC))
            cek = cek_elem.text if cek_elem is not None else None

        common_encryption_scheme = None
        explicit_iv = None

        if "commonEncryptionScheme" in xml.attrib:
            common_encryption_scheme = xml.attrib["commonEncryptionScheme"]
        if "explicitIV" in xml.attrib:
            explicit_iv = xml.attrib["explicitIV"]

        return ContentKey(kid, cek, common_encryption_scheme, explicit_iv,
                          value_mac)
