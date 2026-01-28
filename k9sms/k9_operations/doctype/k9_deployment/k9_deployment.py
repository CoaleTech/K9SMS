# -*- coding: utf-8 -*-
from __future__ import annotations

import frappe
from frappe.model.document import BaseDocument
from frappe.utils import time_diff_in_seconds


class K9Deployment(BaseDocument):
	def validate(self):
		"""Validate deployment data"""
		self.validate_k9_availability()

	def validate_k9_availability(self):
		"""Validate that K9 is available for deployment"""
		if self.k9_profile:
			k9_status = frappe.db.get_value("K9 Profile", self.k9_profile, "status")
			if k9_status == "Medical Leave":
				frappe.throw(
					f"K9 is on Medical Leave and cannot be deployed. "
					f"Please create a new deployment after medical clearance."
				)
			if k9_status == "Retired":
				frappe.throw(
					f"K9 is Retired and cannot be deployed."
				)
			if k9_status == "Deceased":
				frappe.throw(
					f"K9 is Deceased and cannot be deployed."
				)

	def before_save(self):
		"""Calculate duration and check incident report requirement"""
		self.calculate_duration()
		self.check_incident_report_requirement()

	def calculate_duration(self):
		"""Calculate deployment duration in minutes"""
		if self.start_datetime and self.end_datetime:
			diff_seconds = time_diff_in_seconds(self.end_datetime, self.start_datetime)
			self.duration_minutes = max(0, int(diff_seconds / 60))

	def check_incident_report_requirement(self):
		"""Set incident_report_required flag based on use_of_force or bite_incident"""
		if self.use_of_force or self.bite_incident:
			self.incident_report_required = 1
		else:
			self.incident_report_required = 0

	def on_submit(self):
		"""Update K9 Profile deployment statistics"""
		self.update_profile_stats()

	def on_cancel(self):
		"""Revert K9 Profile deployment statistics"""
		self.revert_profile_stats()

	def update_profile_stats(self):
		"""Update K9 Profile with deployment statistics"""
		if not self.k9_profile:
			return

		k9_profile = frappe.get_doc("K9 Profile", self.k9_profile)

		# Increment total deployments
		if k9_profile.total_deployments:
			k9_profile.total_deployments += 1
		else:
			k9_profile.total_deployments = 1

		# Increment positive alerts if any
		if self.positive_alerts:
			if k9_profile.total_positive_alerts:
				k9_profile.total_positive_alerts += self.positive_alerts
			else:
				k9_profile.total_positive_alerts = self.positive_alerts

		k9_profile.save()

	def revert_profile_stats(self):
		"""Revert K9 Profile deployment statistics on cancel"""
		if not self.k9_profile:
			return

		k9_profile = frappe.get_doc("K9 Profile", self.k9_profile)

		# Decrement total deployments
		if k9_profile.total_deployments and k9_profile.total_deployments > 0:
			k9_profile.total_deployments -= 1

		# Decrement positive alerts if any
		if self.positive_alerts:
			if k9_profile.total_positive_alerts:
				k9_profile.total_positive_alerts = max(0, k9_profile.total_positive_alerts - self.positive_alerts)

		k9_profile.save()
