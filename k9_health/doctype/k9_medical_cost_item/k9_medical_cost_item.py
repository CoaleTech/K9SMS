# Copyright (c) 2026, K9SMS and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class K9MedicalCostItem(Document):
	"""K9 Medical Cost Item - Child table for cost items in K9 Medical Record"""

	pass


# Auto-calculate amount when quantity or rate changes
def calculate_amount(doc, method=None):
	"""Calculate amount as quantity * rate"""
	if doc.quantity and doc.rate:
		doc.amount = doc.quantity * doc.rate
	elif doc.quantity:
		doc.amount = 0
	else:
		doc.amount = 0


# Auto-generated types - for Frappe v16 compatibility
__all__ = ["K9MedicalCostItem"]
