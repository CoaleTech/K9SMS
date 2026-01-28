# Copyright (c) 2026, CoaleTech and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe import _

class K9MedicalLeave(Document):
	def validate(self):
		"""Validate the medical leave record"""
		# Ensure to_date is after from_date if both are specified
		if self.to_date and self.from_date and self.to_date < self.from_date:
			frappe.throw(_("To Date cannot be before From Date"))

	def on_submit(self):
		"""Update K9 Profile status when medical leave is submitted"""
		self.update_k9_status()

	def on_cancel(self):
		"""Update K9 Profile status when medical leave is cancelled"""
		self.update_k9_status_on_cancel()

	def update_k9_status(self):
		"""Update the K9 Profile status to Medical Leave"""
		if not self.k9_profile:
			return

		# Get the K9 Profile
		profile = frappe.get_doc("K9 Profile", self.k9_profile)

		# Update status to Medical Leave
		profile.status = "Medical Leave"
		profile.status_reason = self.reason[:140] if self.reason else ""  # Truncate to fit field
		profile.status_changed_on = frappe.utils.today()
		profile.status_changed_by = frappe.session.user

		profile.save(ignore_permissions=True)
		frappe.msginfo(_("K9 Profile status updated to Medical Leave"))

	def update_k9_status_on_cancel(self):
		"""Update the K9 Profile status when medical leave is cancelled"""
		if not self.k9_profile:
			return

		# Get the K9 Profile
		profile = frappe.get_doc("K9 Profile", self.k9_profile)

		# Revert status to Active - this could be enhanced to check previous status
		profile.status = "Active"
		profile.status_reason = ""
		profile.status_changed_on = frappe.utils.today()
		profile.status_changed_by = frappe.session.user

		profile.save(ignore_permissions=True)
		frappe.msginfo(_("K9 Profile status reverted to Active"))
