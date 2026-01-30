# Copyright (c) 2026, K9SMS and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import today, nowtime, get_datetime, time_diff_in_seconds


class K9FeedingLog(Document):
	def validate(self):
		"""Validate feeding log before save"""
		self.validate_feeding_date()
		self.validate_amounts()

	def validate_feeding_date(self):
		"""Validate that feeding date is not in the future"""
		if self.feeding_date and self.feeding_date > today():
			frappe.throw(_("Feeding date cannot be in the future"))

	def validate_amounts(self):
		"""Validate that actual amount is positive"""
		if self.actual_amount_grams and self.actual_amount_grams <= 0:
			frappe.throw(_("Actual amount must be greater than zero"))

	def before_insert(self):
		"""Prefill diet plan information from active diet plan"""
		self.prefill_from_diet_plan()

	def before_save(self):
		"""Calculate variance and update fields"""
		self.calculate_variance()

	def on_submit(self):
		"""Create stock entry if warehouse is specified"""
		self.create_stock_entry()

	def prefill_from_diet_plan(self):
		"""Prefill diet plan information from active K9 Diet Plan"""
		if not self.k9_profile:
			return

		# Get active diet plan for this K9
		diet_plan = frappe.get_all(
			"K9 Diet Plan",
			filters={
				"k9_profile": self.k9_profile,
				"docstatus": 1,  # Only submitted diet plans
				"start_date": ["<=", self.feeding_date or today()],
				"end_date": ["in", [None, "", ">=", self.feeding_date or today()]]
			},
			fields=["name", "food_item", "daily_calories", "meals_per_day"],
			order_by="start_date desc",
			limit=1
		)

		if diet_plan:
			plan = diet_plan[0]
			self.diet_plan = plan.name
			if not self.food_item and plan.get("food_item"):
				self.food_item = plan.food_item

			# Calculate meal portion based on meals per day
			meals_per_day = plan.get("meals_per_day") or 2
			if not self.planned_amount_grams and plan.get("daily_calories"):
				# Estimate grams from daily calories (approximate: 1 kcal ~ 1g for dog food)
				daily_grams = plan.daily_calories
				self.planned_amount_grams = round(daily_grams / meals_per_day)

			if not self.actual_amount_grams and self.planned_amount_grams:
				self.actual_amount_grams = self.planned_amount_grams

	def calculate_variance(self):
		"""Calculate variance between planned and actual amounts"""
		if self.planned_amount_grams and self.actual_amount_grams:
			self.variance_grams = self.actual_amount_grams - self.planned_amount_grams
			if self.planned_amount_grams > 0:
				self.variance_percent = round((self.variance_grams / self.planned_amount_grams) * 100, 1)
			else:
				self.variance_percent = 0

	def create_stock_entry(self):
		"""Create stock entry for food consumption if warehouse is specified"""
		if not self.warehouse:
			return

		# Check if food item is an Item in ERPNext
		if not self.food_item:
			return

		# Check if Item exists
		item_exists = frappe.db.exists("Item", self.food_item)
		if not item_exists:
			return

		try:
			# Create stock entry for consumption
			stock_entry = frappe.get_doc({
				"doctype": "Stock Entry",
				"stock_entry_type": "Material Consumption",
				"company": frappe.defaults.get_defaults().get("company"),
				"k9_feeding_log": self.name,  # Reference to feeding log
				"items": [
					{
						"item_code": self.food_item,
						"qty": self.actual_amount_grams / 1000,  # Convert grams to kg for stock
						"s_warehouse": self.warehouse,
						"uom": "kg"
					}
				]
			})

			stock_entry.submit()
			self.stock_entry = stock_entry.name

		except Exception as e:
			# Log error for tracking but don't fail the feeding log submission
			error_msg = _("Stock entry could not be created for {0}: {1}").format(self.food_item, str(e))
			frappe.log_error(error_msg, "K9 Feeding Log Stock Entry")
			frappe.msgprint(_("Note: Stock entry could not be created. The feeding log was saved anyway."))
