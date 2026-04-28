"""
Root CPIX class
"""
from . import etree, ContentKeyList, DRMSystemList, UsageRuleList, PeriodList,\
    KeyPeriodFilter, DeliveryDataList, XSI, NSMAP
from .base import CPIXComparableBase


class CPIX(CPIXComparableBase):
    def __init__(self,
                 content_keys=None,
                 drm_systems=None,
                 usage_rules=None,
                 periods=None,
                 content_id=None,
                 version=None,
                 delivery_datas=None):
        self._content_keys = ContentKeyList()
        self._drm_systems = DRMSystemList()
        self._usage_rules = UsageRuleList()
        self._periods = PeriodList()
        self._delivery_datas = DeliveryDataList()
        self._content_id = None
        self._version = None

        if content_keys is not None:
            self.content_keys = content_keys
        if drm_systems is not None:
            self.drm_systems = drm_systems
        if usage_rules is not None:
            self.usage_rules = usage_rules
        if periods is not None:
            self.periods = periods
        if content_id is not None:
            self.content_id = content_id
        if delivery_datas is not None:
            self.delivery_datas = delivery_datas

        self.version = version

    @property
    def content_keys(self):
        pass

    @content_keys.setter
    def content_keys(self, content_keys):
        pass

    @property
    def drm_systems(self):
        pass

    @drm_systems.setter
    def drm_systems(self, drm_systems):
        pass

    @property
    def usage_rules(self):
        pass

    @usage_rules.setter
    def usage_rules(self, usage_rules):
        pass

    @property
    def periods(self):
        pass

    @periods.setter
    def periods(self, periods):
        pass

    @property
    def content_id(self):
        pass

    @content_id.setter
    def content_id(self, content_id):
        pass

    @property
    def version(self):
        pass

    @version.setter
    def version(self, version):
        pass

    @property
    def delivery_datas(self):
        pass

    @delivery_datas.setter
    def delivery_datas(self, delivery_datas):
        pass

    def element(self):
        pass

    @staticmethod
    def parse(xml):
        """
        Parse a CPIX xml
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        new_cpix = CPIX()

        if "contentId" in xml.attrib:
            new_cpix.content_id = xml.attrib["contentId"]

        if "version" in xml.attrib:
            new_cpix.version = xml.attrib["version"]

        for element in xml.getchildren():
            tag = etree.QName(element.tag).localname

            if tag == "ContentKeyList":
                new_cpix.content_keys = ContentKeyList.parse(element)
            if tag == "DRMSystemList":
                new_cpix.drm_systems = DRMSystemList.parse(element)
            if tag == "ContentKeyUsageRuleList":
                new_cpix.usage_rules = UsageRuleList.parse(element)
            if tag == "ContentKeyPeriodList":
                new_cpix.periods = PeriodList.parse(element)
            if tag == "DeliveryDataList":
                new_cpix.delivery_datas = DeliveryDataList.parse(element)

        return new_cpix

    # content check functions
    def check_usage_rules(self):
        """
        Checks each usage rule references a valid content key
        """
        pass

    def check_drm_systems(self):
        """
        Checks each drm system references a valid content key
        """
        pass

    def check_period_filters(self):
        """
        Checks each period filter references a valid period
        """
        pass

    def validate_content(self):
        """
        Confirms content is valid:
            usage rules must reference a valid content key
            drm systems must reference a valid content key
            period filters in usage rules must reference a valid period
        """
        pass
