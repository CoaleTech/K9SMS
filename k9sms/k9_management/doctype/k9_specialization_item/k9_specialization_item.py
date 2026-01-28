# Copyright (c) 2026, CoaleTech and contributors
# License: MIT. See LICENSE

from frappe.model.document import Document


class K9SpecializationItem(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		specialization: DF.Link["K9 Specialization"]
	# end: auto-generated types

	pass
