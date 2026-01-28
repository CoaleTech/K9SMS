# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import frappe
from frappe.model.document import Document

class K9MedicalRecord(Document):
	def before_save(self):
		self.calculate_costs()

	def calculate_costs(self):
		"""Calculate total cost from cost_items child table"""
		total = 0
		if self.cost_items:
			for item in self.cost_items:
				if item.quantity and item.rate:
					item.amount = item.quantity * item.rate
				if item.amount:
					total += item.amount
		self.total_cost = total

	def on_submit(self):
		"""Update K9 Profile health status when medical record is submitted"""
		self.update_profile_health()

	def update_profile_health(self):
		"""Update the linked K9 Profile's health information"""
		if self.k9_profile:
			profile = frappe.get_doc("K9 Profile", self.k9_profile)

			# Update weight if recorded
			if self.weight_kg:
				profile.current_weight_kg = self.weight_kg

			# Update health status based on visit type
			if self.visit_type in ["Illness", "Injury", "Emergency"]:
				profile.health_status = "Under Medical Care"
				profile.health_alert_level = "High"
			elif self.visit_type == "Routine Checkup":
				profile.health_status = "Healthy"
				profile.health_alert_level = "Normal"

			profile.save()
