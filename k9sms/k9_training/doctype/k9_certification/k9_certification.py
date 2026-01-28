# Copyright (c) 2026, CoaleTech and contributors
# License: MIT. See LICENSE

from frappe.model.document import Document
from frappe import _
import frappe
from datetime import datetime


class K9Certification(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		naming_series: DF.Select
		k9_profile: DF.Link
		specialization: DF.Link
		certification_date: DF.Date
		expiry_date: DF.Date
		certifying_body: DF.Data
		certificate_number: DF.Data
		instructor_name: DF.Data
		training_hours_completed: DF.Float
		proficiency_score: DF.Percent
		days_until_expiry: DF.Int
		status: DF.Select
		notes: DF.TextEditor
	# end: auto-generated types

	def validate(self):
		"""Validate certification dates"""
		if self.certification_date and self.expiry_date:
			if self.expiry_date < self.certification_date:
				frappe.throw(_("Expiry date cannot be before certification date"))

	def before_save(self):
		"""Calculate status and days until expiry before saving"""
		self.update_status()

	def update_status(self):
		"""Update certification status based on expiry date"""
		if self.expiry_date:
			today = frappe.utils.today()
			days_remaining = frappe.utils.date_diff(self.expiry_date, today)
			self.days_until_expiry = days_remaining

			if days_remaining < 0:
				self.status = "Expired"
			elif days_remaining <= 30:
				self.status = "Expiring Soon"
			else:
				self.status = "Valid"

	def on_submit(self):
		"""Update K9 Profile certification status on submit"""
		self.update_profile_status()

	def update_profile_status(self):
		"""Update the K9 Profile with latest certification information"""
		if self.k9_profile:
			# Update the K9 Profile's certification status
			# This will reference the profile's certification_status field
			profile = frappe.get_doc("K9 Profile", self.k9_profile)
			profile.certification_status = self.status
			profile.save()

			# Also update the related specialization in the profile's specializations table
			if profile.specializations:
				for spec in profile.specializations:
					if spec.specialization == self.specialization:
						spec.certified = 1
						spec.certification_date = self.certification_date
						spec.certification_expiry = self.expiry_date
						break

			profile.save()
