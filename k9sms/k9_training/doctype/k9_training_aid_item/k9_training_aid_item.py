# Copyright (c) 2026, CoaleTech and contributors
# License: MIT. See LICENSE

from frappe.model.document import Document


class K9TrainingAidItem(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		aid_name: DF.Data
		aid_type: DF.Select
		description: DF.SmallText
	# end: auto-generated types

	pass
