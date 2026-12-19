# -------------------------------------------------------------------------------
# (c) 2023 Siemens AG
# All Rights Reserved.
# Author: thomas.graf@siemens.com
#
# Licensed under the MIT license.
# SPDX-License-Identifier: MIT
# -------------------------------------------------------------------------------

import xml.etree.ElementTree as ET
from typing import List, Optional


class XmlBase:
    """Common base class to XML serialization."""
    CDATA_ID = "![CDATA["

    def CDATA(self, text: str = "") -> ET.Element:
        """Helper method to allow serialization of CDATA."""
        element = ET.Element(self.CDATA_ID)
        element.text = text
        return element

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
