# Copyright (c) 2026, CoaleTech and contributors
# License: MIT. See LICENSE

from frappe.model.document import Document


class K9ResponseTimeItem(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		trial_number: DF.Int
		response_time_seconds: DF.Float
		result: DF.Select
		notes: DF.Data
	# end: auto-generated types

	pass
