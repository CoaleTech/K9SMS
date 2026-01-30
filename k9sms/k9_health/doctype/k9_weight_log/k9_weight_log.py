# -*- coding: utf-8 -*-
from __future__ import unicode_literals

import frappe
from frappe.model.document import Document
from frappe.utils import flt
from k9sms.config import (
	WEIGHT_CHANGE_PERCENT_ALERT,
	WEIGHT_CHANGE_PERCENT_MODERATE,
	BCS_UNDERWEIGHT_THRESHOLD,
	BCS_OVERWEIGHT_THRESHOLD
)


class K9WeightLog(Document):
	def before_save(self):
		self.calculate_variance()

	def calculate_variance(self):
		"""Fetch previous weight log entry and calculate weight change."""
		if not self.k9_profile or not self.weight_kg:
			return

		# Fetch the most recent weight log for this K9 before this record
		previous_log = frappe.db.get_value(
			"K9 Weight Log",
			{
				"k9_profile": self.k9_profile,
				"name": ["!=", self.name] if self.name else ("!=", ""),
				"docstatus": ["!=", 2]
			},
			["weight_kg", "log_date"],
			order_by="log_date desc, creation desc",
			as_dict=True
		)

		if previous_log and previous_log.weight_kg:
			self.previous_weight_kg = flt(previous_log.weight_kg, 2)
			self.weight_change_kg = flt(self.weight_kg) - self.previous_weight_kg

			# Calculate percentage change
			if self.previous_weight_kg != 0:
				self.weight_change_percent = flt(
					(self.weight_change_kg / self.previous_weight_kg) * 100, 1
				)
			else:
				self.weight_change_percent = 0
		else:
			self.previous_weight_kg = 0
			self.weight_change_kg = 0
			self.weight_change_percent = 0

	def on_submit(self):
		"""Update K9 Profile with current weight."""
		self.update_profile_weight()

	def update_profile_weight(self):
		"""Update the K9 Profile's current weight."""
		if not self.k9_profile:
			return

		profile = frappe.get_doc("K9 Profile", self.k9_profile)

		# Update current weight
		profile.current_weight_kg = flt(self.weight_kg, 2)

		# Calculate weight status based on body condition score if available
		if self.body_condition_score:
			if self.body_condition_score < BCS_UNDERWEIGHT_THRESHOLD:
				profile.weight_status = "Underweight"
			elif self.body_condition_score > BCS_OVERWEIGHT_THRESHOLD:
				profile.weight_status = "Overweight"
			else:
				profile.weight_status = "Normal"

			# Set alert level if significant weight change
			if abs(self.weight_change_percent or 0) > WEIGHT_CHANGE_PERCENT_MODERATE:
				profile.weight_status = "Alert"

		profile.save()
