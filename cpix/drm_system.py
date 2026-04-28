"""
DRM System classes
"""
from . import etree, uuid, b64decode, BinasciiError, VALID_SYSTEM_IDS
from .base import CPIXComparableBase, CPIXListBase


class DRMSystemList(CPIXListBase):
    """List of DRMSystems"""

    def check(self, value):
        pass

    def element(self):
        pass

    @staticmethod
    def parse(xml):
        """
        Parse and return new DRMSystemList
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        new_drm_system_list = DRMSystemList()

        for element in xml.getchildren():
            tag = etree.QName(element.tag).localname
            if tag == "DRMSystem":
                new_drm_system_list.append(DRMSystem.parse(element))

        return new_drm_system_list


class DRMSystem(CPIXComparableBase):
    """
    DRMSystem element
    Has required attributes:
        kid: key ID
        systemId: DRM system ID
    And optional child elements depending on context (all are base64 encoded):
        PSSH: PSSH box for insertion in ISOBMFF output
        ContentProtectionData: ContentProtection XML for DASH manifest
        HLSSignalingData: signaling information for HLS manifest
    """

    def __init__(
        self,
        kid,
        system_id,
        pssh=None,
        content_protection_data=None,
        hls_signaling_data=None,
        hls_signaling_data_master=None,
    ):
        self._kid = None
        self._system_id = None
        self._pssh = None
        self._content_protection_data = None
        self._hls_signaling_data = None
        self._hls_signaling_data_master = None

        self.kid = kid
        self.system_id = system_id
        if pssh is not None:
            self.pssh = pssh
        if content_protection_data is not None:
            self.content_protection_data = content_protection_data
        if hls_signaling_data is not None:
            self.hls_signaling_data = hls_signaling_data
        if hls_signaling_data_master is not None:
            self.hls_signaling_data_master = hls_signaling_data_master

    @property
    def kid(self):
        pass

    @kid.setter
    def kid(self, kid):
        pass

    @property
    def system_id(self):
        pass

    @system_id.setter
    def system_id(self, system_id):
        pass

    @property
    def pssh(self):
        pass

    @pssh.setter
    def pssh(self, pssh):
        pass

    @property
    def content_protection_data(self):
        pass

    @content_protection_data.setter
    def content_protection_data(self, content_protection_data):
        pass

    @property
    def hls_signaling_data(self):
        pass

    @hls_signaling_data.setter
    def hls_signaling_data(self, hls_signaling_data):
        pass

    @property
    def hls_signaling_data_master(self):
        pass

    @hls_signaling_data_master.setter
    def hls_signaling_data_master(self, hls_signaling_data_master):
        pass

    def element(self):
        """Returns XML element"""
        pass

    @staticmethod
    def parse(xml):
        """
        Parse XML and return DRMSystem
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        kid = xml.attrib["kid"]
        system_id = xml.attrib["systemId"]

        pssh = None
        content_protection_data = None
        hls_signaling_data = None
        hls_signaling_data_master = None

        if xml.find("{*}PSSH") is not None:
            pssh = xml.find("{*}PSSH").text
        if xml.find("{*}ContentProtectionData") is not None:
            content_protection_data = xml.find("{*}ContentProtectionData").text
        for element in xml.findall("{*}HLSSignalingData"):
            if (
                "playlist" not in element.attrib
                or element.attrib["playlist"] == "media"
                or element.attrib["playlist"] == "variant"
            ):
                hls_signaling_data = element.text
            elif (
                "playlist" in element.attrib
                and element.attrib["playlist"] == "master"
            ):
                hls_signaling_data_master = element.text

        return DRMSystem(
            kid,
            system_id,
            pssh,
            content_protection_data,
            hls_signaling_data,
            hls_signaling_data_master,
        )
