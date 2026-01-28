# Copyright (c) 2026, CoaleTech and contributors
# License: MIT. See LICENSE

from frappe.model.document import Document


class K9KennelFacility(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		facility_name: DF.Data
		facility_type: DF.Select
		status: DF.Select
		warehouse: DF.Link
		capacity: DF.Int
		address: DF.SmallText
		geolocation: DF.Geolocation
		contact_person: DF.Link
		contact_phone: DF.Data
	# end: auto-generated types

	pass
