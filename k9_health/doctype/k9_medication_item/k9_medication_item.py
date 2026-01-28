# Copyright (c) 2026, K9SMS and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class K9MedicationItem(Document):
	"""K9 Medication Item - Child table for medications in K9 Medical Record"""

	pass


# On change methods and hooks can be added here if needed
def validate_duration_days(doc, method=None):
	"""Validate duration_days is positive if set"""
	if doc.duration_days and doc.duration_days < 0:
		frappe.throw("Duration (Days) cannot be negative")


# Auto-generated types - for Frappe v16 compatibility
__all__ = ["K9MedicationItem"]
