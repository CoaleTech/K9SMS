# Copyright (c) 2026, K9SMS and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import today


class K9DietPlan(Document):
	def validate(self):
		"""Validate diet plan before save"""
		self.validate_dates()
		self.validate_overlapping_plans()

	def validate_dates(self):
		"""Validate that end date is after start date"""
		if self.end_date and self.start_date:
			if self.end_date < self.start_date:
				frappe.throw(_("End date cannot be before start date"))

	def validate_overlapping_plans(self):
		"""Validate that there are no overlapping active diet plans for the same K9"""
		if not self.k9_profile or self.docstatus == 1:
			return

		# Check for overlapping plans (only for submitted documents)
		overlapping = frappe.get_all(
			"K9 Diet Plan",
			filters={
				"k9_profile": self.k9_profile,
				"docstatus": 1,
				"name": ["!=", self.name] if self.name else ("!=", ""),
				"status": "Active",
				"start_date": ["<=", self.end_date or "2099-12-31"],
				"end_date": [">=", self.start_date]
			},
			fields=["name", "plan_name", "start_date", "end_date"]
		)

		if overlapping:
			plan = overlapping[0]
			frappe.throw(_("There is already an active diet plan for this K9 that overlaps with this period: {0} ({1} to {2})").format(
				plan.plan_name,
				plan.start_date,
				plan.end_date or "Ongoing"
			))

	def on_submit(self):
		"""Handle diet plan submission"""
		self.update_status()

	def on_cancel(self):
		"""Handle diet plan cancellation"""
		self.status = "Cancelled"

	def update_status(self):
		"""Update diet plan status based on dates"""
		today_date = today()

		if self.end_date and self.end_date < today_date:
			self.status = "Completed"
		elif self.start_date <= today_date:
			self.status = "Active"
		else:
			self.status = "Inactive"

	def get_active_diet_plan(self, k9_profile, date=None):
		"""
		Get the active diet plan for a K9 on a specific date
		This is a helper method that can be called from other doctypes
		"""
		if not date:
			date = today()

		diet_plan = frappe.get_all(
			"K9 Diet Plan",
			filters={
				"k9_profile": k9_profile,
				"docstatus": 1,
				"status": "Active",
				"start_date": ["<=", date],
				"end_date": ["in", [None, "", ">=", date]]
			},
			fields=["name", "plan_name", "food_item", "grams_per_meal", "meals_per_day",
					"daily_calories", "special_instructions"],
			order_by="start_date desc",
			limit=1
		)

		return diet_plan[0] if diet_plan else None
