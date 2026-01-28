# -*- coding: utf-8 -*-
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
	from frappe.types import TYPE_CHECKING as FRAPPE_TYPE_CHECKING

	if FRAPPE_TYPE_CHECKING:
		from frappe.model.document import BaseDocument
		from k9_deployment.k9_deployment import K9Deployment

		DocType = K9Deployment
	else:
		DocType = BaseDocument

else:
	DocType = BaseDocument  # type: ignore


TYPES = DocType
