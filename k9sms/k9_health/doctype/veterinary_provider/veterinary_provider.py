# Copyright (c) 2026, K9SMS and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class VeterinaryProvider(Document):
	pass


# Copyright (c) 2026, K9SMS and contributors
# For license information, please see license.txt

# noautoload

# File: veterinary_provider.py


__all__ = ['VeterinaryProvider']


# def on_doctype_update():
# 	frappe.db.add_unique("Veterinary Provider", "provider_name")


# def on_doctype_update():
# 	frappe.db.add_index("Veterinary Provider", ["provider_type"])
