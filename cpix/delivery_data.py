"""
Delivery Data classes
"""
from . import etree, b64decode, BinasciiError, NSMAP, DS, PSKC, ENC, \
    CONTENT_KEY_WRAPPING_ALGORITHM, DOCUMENT_KEY_WRAPPING_ALGORITHM, \
    ENCRYPTED_KEY_MAC_ALGORITHM
from .base import CPIXComparableBase, CPIXListBase


class DeliveryDataList(CPIXListBase):
    """List of DeliveryDatas"""

    def check(self, value):
        pass

    def element(self):
        pass

    @staticmethod
    def parse(xml):
        """
        Parse and return new DeliveryDataList
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        new_delivery_data_list = DeliveryDataList()

        for element in xml.getchildren():
            tag = etree.QName(element.tag).localname
            if tag == "DeliveryData":
                new_delivery_data_list.append(DeliveryData.parse(element))

        return new_delivery_data_list


class DeliveryKey():
    """
    DeliveryKey element
    Has child elements:
        X509Data: contains a X509 Certificate
    """
    def __init__(self, certificate):
        self._certificate = None

        self.certificate = certificate

    @property
    def certificate(self):
        pass

    @certificate.setter
    def certificate(self, certificate):
        pass

    def element(self):
        """Returns XML element"""
        pass

    @staticmethod
    def parse(xml):
        """
        Parse XML and return DeliveryKey
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        cert = xml.find(".//{{{ds}}}X509Certificate".format(ds=DS)).text

        return DeliveryKey(cert)


class DocumentKey():
    """
    DocumentKey element
    Has child elements:
        Data: contains the encrypted document Key
    """
    def __init__(self, cipher_value):
        self._cipher_value = None

        self.cipher_value = cipher_value

    @property
    def cipher_value(self):
        pass

    @cipher_value.setter
    def cipher_value(self, cipher_value):
        pass

    def element(self):
        """Returns XML element"""
        pass

    @staticmethod
    def parse(xml):
        """
        Parse XML and return DocumentKey
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        cipher_value = xml.find(
            ".//{{{enc}}}CipherValue".format(enc=ENC)).text

        return DocumentKey(cipher_value)


class MACMethod():
    """
    MACMethod element
    Has child elements:
        Key: contains encrypted MAC Key
    """
    def __init__(self, cipher_value):
        self._cipher_value = None
        self.cipher_value = cipher_value

    @property
    def cipher_value(self):
        pass

    @cipher_value.setter
    def cipher_value(self, cipher_value):
        pass

    def element(self):
        """Returns XML element"""
        pass

    @staticmethod
    def parse(xml):
        """
        Parse XML and return MACMethod
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        cipher_value = xml.find(".//{{{enc}}}CipherValue".format(enc=ENC)).text

        return MACMethod(cipher_value)


class DeliveryData(CPIXComparableBase):
    """
    DeliveryData element
    Has child elements:
        delivery_key: DeliveryKey
        document_key: DocumentKey
    Has (technically) optional child element:
        mac_method:   MACMethod
    """

    def __init__(self, delivery_key, document_key, mac_method=None):
        self._delivery_key = None
        self._document_key = None
        self._mac_method = None

        self.delivery_key = delivery_key
        self.document_key = document_key
        self.mac_method = mac_method

    @property
    def delivery_key(self):
        pass

    @delivery_key.setter
    def delivery_key(self, delivery_key):
        pass

    @property
    def document_key(self):
        pass

    @document_key.setter
    def document_key(self, document_key):
        pass

    @property
    def mac_method(self):
        pass

    @mac_method.setter
    def mac_method(self, mac_method):
        pass

    def element(self):
        """Returns XML element"""
        pass

    @staticmethod
    def parse(xml):
        """
        Parse XML and return DeliveryData
        """
        if isinstance(xml, (str, bytes)):
            xml = etree.fromstring(xml)

        mac_method = None

        for element in xml.getchildren():
            tag = etree.QName(element.tag).localname
            if tag == "DeliveryKey":
                delivery_key = DeliveryKey.parse(element)
            if tag == "DocumentKey":
                document_key = DocumentKey.parse(element)
            if tag == "MACMethod":
                mac_method = MACMethod.parse(element)

        return DeliveryData(delivery_key, document_key, mac_method)
