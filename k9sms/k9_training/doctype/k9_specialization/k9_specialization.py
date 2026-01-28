# Copyright (c) 2026, CoaleTech and contributors
# License: MIT. See LICENSE

from frappe.model.document import Document


class K9Specialization(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		specialization_name: DF.Data
		specialization_code: DF.Data
		category: DF.Select
		certifying_body: DF.Data
		certification_validity_months: DF.Int
		initial_training_hours: DF.Int
		monthly_maintenance_hours: DF.Int
		minimum_proficiency_score: DF.Percent
		recertification_requirements: DF.SmallText
		description: DF.TextEditor
	# end: auto-generated types

	pass
