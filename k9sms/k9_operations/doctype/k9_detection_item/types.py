# -*- coding: utf-8 -*-
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
	from frappe.types import TYPE_CHECKING as FRAPPE_TYPE_CHECKING

	if FRAPPE_TYPE_CHECKING:
		from frappe.model.document import BaseDocument
		from k9_detection_item.k9_detection_item import K9DetectionItem

		DocType = K9DetectionItem
	else:
		from frappe.model.document import BaseDocument
		DocType = BaseDocument

else:
	from frappe.model.document import BaseDocument
	DocType = BaseDocument  # type: ignore


TYPES = DocType
