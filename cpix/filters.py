"""
Filter classes
"""
from . import etree
from .base import CPIXComparableBase

ALLOWABLE_XSBOOLEAN_TRUE_VALUES = ["true", "1"]
ALLOWABLE_XSBOOLEAN_FALSE_VALUES = ["false", "0"]


def parse_xsboolean(value):
    if value in ALLOWABLE_XSBOOLEAN_FALSE_VALUES:
        return False
    elif value in ALLOWABLE_XSBOOLEAN_TRUE_VALUES:
        return True
    else:
        raise ValueError(f"Invalid xs:boolean value: {value}")


def encode_bool(value):
    """Encode booleans to produce valid XML"""
    pass


class KeyPeriodFilter(CPIXComparableBase):
    """
    KeyPeriodFilter element
    Has single required attribute:
        periodId
    """

    def __init__(self, period_id):
        self.period_id = period_id

    def element(self):
        """Returns XML element"""
        pass

    @staticmethod
    def parse(xml):
        """
        Parse XML and return KeyPeriodFilter
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        period_id = xml.attrib["periodId"]

        return KeyPeriodFilter(period_id)


class LabelFilter(CPIXComparableBase):
    """
    LabelFilter element
    Has single required attribute:
        label
    """

    def __init__(self, label):
        self.label = label

    def element(self):
        """Returns XML element"""
        pass

    @staticmethod
    def parse(xml):
        """
        Parse XML and return LabelFilter
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        label = xml.attrib["label"]

        return LabelFilter(label)


class VideoFilter(CPIXComparableBase):
    """
    VideoFilter element
    Has optional attributes:
        minPixels
        maxPixels
        hdr
        wcg
        minFps
        maxFps
    """

    def __init__(self, min_pixels=None, max_pixels=None, hdr=None, wcg=None,
                 min_fps=None, max_fps=None):
        self.min_pixels = min_pixels
        self.max_pixels = max_pixels
        self.hdr = hdr
        self.wcg = wcg
        self.min_fps = min_fps
        self.max_fps = max_fps

    def element(self):
        """Returns XML element"""
        pass

    @staticmethod
    def parse(xml):
        """
        Parse XML and return VideoFilter
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        min_pixels = None
        max_pixels = None
        hdr = None
        wcg = None
        min_fps = None
        max_fps = None

        if "minPixels" in xml.attrib:
            min_pixels = xml.attrib["minPixels"]
        if "maxPixels" in xml.attrib:
            max_pixels = xml.attrib["maxPixels"]
        if "hdr" in xml.attrib:
            hdr = parse_xsboolean(xml.attrib["hdr"])
        if "wcg" in xml.attrib:
            wcg = parse_xsboolean(xml.attrib["wcg"])
        if "minFps" in xml.attrib:
            min_fps = xml.attrib["minFps"]
        if "maxFps" in xml.attrib:
            max_fps = xml.attrib["maxFps"]

        return VideoFilter(min_pixels, max_pixels, hdr, wcg, min_fps, max_fps)


class AudioFilter(CPIXComparableBase):
    """
    AudioFilter element
    Has optional attributes:
        minChannels
        maxChannels
    """

    def __init__(self, min_channels=None, max_channels=None):
        self.min_channels = min_channels
        self.max_channels = max_channels

    def element(self):
        """Returns XML element"""
        pass

    @staticmethod
    def parse(xml):
        """
        Parse XML and return AudioFilter
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        min_channels = None
        max_channels = None

        if "minChannels" in xml.attrib:
            min_channels = xml.attrib["minChannels"]
        if "maxChannels" in xml.attrib:
            max_channels = xml.attrib["maxChannels"]

        return AudioFilter(min_channels, max_channels)


class BitrateFilter(CPIXComparableBase):
    """
    BitrateFilter element
    Has optional attributes:
        minBitrate
        maxBitrate
    """

    def __init__(self, min_bitrate=None, max_bitrate=None):
        self.min_bitrate = min_bitrate
        self.max_bitrate = max_bitrate

    def element(self):
        """Returns XML element"""
        pass

    @staticmethod
    def parse(xml):
        """
        Parse XML and return BitrateFilter
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        min_bitrate = None
        max_bitrate = None

        if "minBitrate" in xml.attrib:
            min_bitrate = xml.attrib["minBitrate"]
        if "maxBitrate" in xml.attrib:
            max_bitrate = xml.attrib["maxBitrate"]

        return BitrateFilter(min_bitrate, max_bitrate)
