# -------------------------------------------------------------------------------
# (c) 2023 Siemens AG
# All Rights Reserved.
# Author: thomas.graf@siemens.com
#
# Licensed under the MIT license.
# SPDX-License-Identifier: MIT
# -------------------------------------------------------------------------------

import re
import xml.etree.ElementTree as ET
from typing import List, Optional


class XmlBase:
    """Common base class to XML serialization."""
    CDATA_ID = "![CDATA["
    CDATA_PLACEHOLDER_TAG = "cli-support-cdata"
    _CDATA_PLACEHOLDER_RE = re.compile(r'<' + CDATA_PLACEHOLDER_TAG + r' id="(\d+)" />')

    def CDATA(self, text: str = "") -> ET.Element:
        """Create a marker element for a CDATA section.

        The element is turned into a real CDATA section by serialize_with_cdata()."""
        element = ET.Element(self.CDATA_ID)
        element.text = text
        return element

    @classmethod
    def serialize_with_cdata(cls, root: ET.Element) -> str:
        """Serialize the XML tree to a string, writing CDATA marker elements as CDATA sections.

        ElementTree cannot write CDATA sections. Therefore each marker element is first
        replaced by an empty placeholder element, the tree is serialized with the standard
        serializer and then each placeholder is replaced by the real CDATA section.
        A placeholder cannot be faked by user content, because '<' in text and attribute
        values is always escaped by the serializer.

        Note: the given tree is modified (marker elements become placeholder elements)."""
        cdata_texts: List[str] = []
        for elem in list(root.iter(cls.CDATA_ID)):
            elem.tag = cls.CDATA_PLACEHOLDER_TAG
            elem.attrib = {"id": str(len(cdata_texts))}
            cdata_texts.append(elem.text or "")
            elem.text = None
            # drop the indentation after the CDATA section, so that the closing tag directly
            # follows it: "<Content>\n  <![CDATA[text]]></Content>" (established file format)
            elem.tail = None

        def to_cdata(match: "re.Match[str]") -> str:
            text = cdata_texts[int(match.group(1))]
            # "]]>" would terminate the CDATA section early and produce invalid XML,
            # so split it across two CDATA sections: "]]" + "]]><![CDATA[" + ">"
            return "<![CDATA[" + text.replace("]]>", "]]]]><![CDATA[>") + "]]>"

        xml_text = ET.tostring(root, encoding="unicode")
        return cls._CDATA_PLACEHOLDER_RE.sub(to_cdata, xml_text)

    def bool2str(self, value: bool) -> str:
        """Convert bool to string for XML export."""
        if value:
            return "true"

        return "false"

    def get_value(self, elem: ET.Element) -> str:
        if elem.text is not None:
            return elem.text.strip()

        return ""

    def parse_tags(self, text: Optional[str]) -> List[str]:
        """Split a tag list into single tags.

        Tags are separated by commas; if there is no comma, whitespace is
        used as separator. Surrounding whitespace is removed and empty
        entries are dropped, i.e. "a, b" and "a b" both yield ["a", "b"]."""
        if not text:
            return []

        parts = text.split(",") if "," in text else text.split()
        return [tag.strip() for tag in parts if tag.strip()]
