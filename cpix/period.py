"""
Content key classes
"""
from . import etree, NSMAP
from .base import CPIXComparableBase, CPIXListBase
from datetime import datetime
from isodate import datetime_isoformat, parse_datetime


class PeriodList(CPIXListBase):
    """List of Periods"""

    def check(self, value):
        pass

    def element(self):
        pass

    @staticmethod
    def parse(xml):
        """
        Parse and return new PeriodList
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        new_period_list = PeriodList()

        for element in xml.getchildren():
            tag = etree.QName(element.tag).localname
            if tag == "ContentKeyPeriod":
                new_period_list.append(Period.parse(element))

        return new_period_list


class Period(CPIXComparableBase):
    """
    Period element
    Has required attribute:
        id: key ID
    And either:
        index: integer index for the key period
    Or both:
        start: datetime for start of period, either wallclock or media time
        end: datetime for end of period, either wallclock or media time

    index is mutually exclusive with start and end, which are mutually
    inclusive
    """

    def __init__(self, id, index=None, start=None, end=None):
        self._id = None
        self._index = None
        self._start = None
        self._end = None

        self.id = id
        self.index = index
        self.start = start
        self.end = end

    @property
    def id(self):
        pass

    @id.setter
    def id(self, id):
        pass

    @property
    def index(self):
        pass

    @index.setter
    def index(self, index):
        pass

    @property
    def start(self):
        pass

    @start.setter
    def start(self, start):
        pass

    @property
    def end(self):
        pass

    @end.setter
    def end(self, end):
        pass

    def element(self):
        """Returns XML element"""
        pass

    @staticmethod
    def parse(xml):
        """
        Parse XML and return Period
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        id = xml.attrib["id"]

        if "index" in xml.attrib:
            index = int(xml.attrib["index"])
        else:
            index = None
        if "start" in xml.attrib:
            start = xml.attrib["start"]
        else:
            start = None
        if "end" in xml.attrib:
            end = xml.attrib["end"]
        else:
            end = None

        return Period(
            id=id,
            index=index,
            start=start,
            end=end
        )
