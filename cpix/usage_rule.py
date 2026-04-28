"""
Usage rule classes
"""
from . import etree, uuid
from .base import CPIXListBase
from . import AudioFilter, BitrateFilter, VideoFilter, KeyPeriodFilter, \
    LabelFilter


class UsageRuleList(CPIXListBase):
    """List of UsageRules"""

    def check(self, value):
        pass

    def element(self):
        pass

    @staticmethod
    def parse(xml):
        """
        Parse and return new UsageRuleList
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        new_usage_rule_list = UsageRuleList()

        for element in xml.getchildren():
            tag = etree.QName(element.tag).localname

            if tag == "ContentKeyUsageRule":
                usage_rule = UsageRule.parse(element)
                new_usage_rule_list.append(usage_rule)

        return new_usage_rule_list


class UsageRule(CPIXListBase):
    """
    ContentKeyUsageRule element
    Has required attributes:
        kid: key ID to which this rule applies
    And optional child elements:
        KeyPeriodFilter: period id based filters
        LabelFilter: label based filters
        VideoFilter: video based filters
        AudioFilter: audio based filters
        BitrateFilter: bitrate based filters
    """

    def __init__(self, kid, filters=[], intended_track_type=None):
        self.list = list()
        self.extend(list(filters))
        self._kid = None

        self.kid = kid
        self.intended_track_type = intended_track_type

    @property
    def kid(self):
        pass

    @kid.setter
    def kid(self, kid):
        pass

    def check(self, value):
        pass

    def element(self):
        """Returns XML element"""
        pass

    @staticmethod
    def parse(xml):
        """
        Parse and return a UsageRule
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        kid = xml.attrib["kid"]
        new_usage_rule = UsageRule(kid)

        if "intendedTrackType" in xml.attrib:
            new_usage_rule.intended_track_type = xml.attrib["intendedTrackType"]

        for element in xml.getchildren():
            tag = etree.QName(element.tag).localname

            if tag in ["KeyPeriodFilter", "LabelFilter", "VideoFilter",
                       "AudioFilter", "BitrateFilter"]:
                filter = globals()[tag].parse(element)
                new_usage_rule.append(filter)

        return new_usage_rule


class AudioUsageRule(UsageRule):
    """
    Default usage rule for audio, with a single AudioFilter with no parameters
    """
    def __init__(self, kid):
        super().__init__(
            kid=kid,
            filters=[AudioFilter()])


class VideoUsageRule(UsageRule):
    """
    Default usage rule for vide, with a single VideoFilter with no parameters
    """

    def __init__(self, kid):
        super().__init__(
            kid=kid,
            filters=[VideoFilter()])


class SDVideoUsageRule(UsageRule):
    """
    Default usage rule for SD Video
    VideoFilter maxPixels <= 768 * 576
    """

    def __init__(self, kid):
        super().__init__(
            kid=kid,
            filters=[VideoFilter(max_pixels=442368)])


class HDVideoUsageRule(UsageRule):
    """
    Default usage rule for HD Video
    VideoFilter
        minPixels > 768 * 576
        maxPixels <= 1920 * 1080
    """

    def __init__(self, kid):
        super().__init__(
            kid=kid,
            filters=[VideoFilter(
                min_pixels=442369,
                max_pixels=2073600)])


class UHD1VideoUsageRule(UsageRule):
    """
    Default usage rule for UHD1 / 4K Video
    VideoFilter
        minPixels > 1920 * 1080
        maxPixels <= 4096 * 2160
    """

    def __init__(self, kid):
        super().__init__(
            kid=kid,
            filters=[VideoFilter(
                min_pixels=2073601,
                max_pixels=8847360)])


class UHD2VideoUsageRule(UsageRule):
    """
    Default usage rule for UHD2 / 8K Video
    VideoFilter
        minPixels > 4096 * 2160
    """

    def __init__(self, kid):
        super().__init__(
            kid=kid,
            filters=[VideoFilter(min_pixels=8847361)])
