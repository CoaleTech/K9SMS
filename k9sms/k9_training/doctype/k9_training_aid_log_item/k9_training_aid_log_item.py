# Copyright (c) 2026, CoaleTech and contributors
# License: MIT. See LICENSE

from frappe.model.document import Document


class K9TrainingAidLogItem(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		aid_type: DF.Select
		aid_description: DF.Data
		quantity_weight: DF.Data
		placement: DF.Data
		hide_time_minutes: DF.Int
	# end: auto-generated types

	pass
