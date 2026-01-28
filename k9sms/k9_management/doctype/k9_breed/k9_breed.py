# Copyright (c) 2026, CoaleTech and contributors
# License: MIT. See LICENSE

from frappe.model.document import Document


class K9Breed(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		breed_name: DF.Data
		breed_group: DF.Select
		average_lifespan_years: DF.Int
		typical_service_years: DF.Int
		average_weight_male_kg: DF.Float
		average_weight_female_kg: DF.Float
		average_height_male_cm: DF.Float
		average_height_female_cm: DF.Float
		common_health_issues: DF.SmallText
		recommended_tests: DF.SmallText
		breed_notes: DF.TextEditor
	# end: auto-generated types

	pass
