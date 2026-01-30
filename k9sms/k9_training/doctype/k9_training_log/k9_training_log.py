# Copyright (c) 2026, CoaleTech and contributors
# License: MIT. See LICENSE

from frappe.model.document import Document
from frappe import _
import frappe
from datetime import datetime


class K9TrainingLog(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		naming_series: DF.Select
		k9_profile: DF.Link
		training_date: DF.Date
		training_type: DF.Select
		specialization: DF.Link
		start_time: DF.Datetime
		end_time: DF.Datetime
		duration_minutes: DF.Int
		location: DF.Data
		weather_conditions: DF.Data
		trainer: DF.Link
		assistant_trainers: DF.Text
		performance_score: DF.Percent
		average_response_time: DF.Float
		trials_conducted: DF.Int
		trials_successful: DF.Int
		notes: DF.TextEditor
		response_times: DF.Table
		training_aids: DF.Table
	# end: auto-generated types

	def validate(self):
		self.calculate_duration()

	def calculate_duration(self):
		"""Calculate training duration in minutes"""
		if self.start_time and self.end_time:
			start = frappe.utils.get_datetime(self.start_time)
			end = frappe.utils.get_datetime(self.end_time)
			duration = int((end - start).total_seconds() / 60)
			if duration > 0:
				self.duration_minutes = duration

	def before_save(self):
		self.calculate_metrics()

	def calculate_metrics(self):
		"""Calculate training performance metrics"""
		# Calculate trials conducted and successful
		trials = len(self.response_times) if self.response_times else 0
		self.trials_conducted = trials

		if trials > 0:
			successful = sum(1 for item in self.response_times if item.result == "Success")
			self.trials_successful = successful

			# Calculate performance score
			self.performance_score = int((successful / trials) * 100) if trials > 0 else 0

			# Calculate average response time
			response_times = [
				float(item.response_time_seconds) for item in self.response_times
				if item.response_time_seconds and item.response_time_seconds > 0
			]
			if response_times:
				self.average_response_time = round(sum(response_times) / len(response_times), 2)
			else:
				self.average_response_time = 0
		else:
			self.trials_successful = 0
			self.performance_score = 0
			self.average_response_time = 0

	def on_submit(self):
		"""Update K9 Profile training statistics"""
		self.update_profile_stats()

	def update_profile_stats(self):
		"""Update K9 Profile with training statistics"""
		if not self.k9_profile:
			return

		# Update total training hours in profile
		total_hours = frappe.db.sql("""
			SELECT SUM(duration_minutes) as total_minutes
			FROM `tabK9 Training Log`
			WHERE k9_profile = %s AND docstatus = 1
		""", (self.k9_profile,), as_dict=True)[0].total_minutes or 0

		frappe.db.set_value("K9 Profile", self.k9_profile, "total_training_hours", round(total_hours / 60, 2))

		# Update hours this month
		from frappe.utils import get_first_day, today
		this_month = get_first_day(today())
		monthly_hours = frappe.db.sql("""
			SELECT SUM(duration_minutes) as monthly_minutes
			FROM `tabK9 Training Log`
			WHERE k9_profile = %s AND training_date >= %s AND docstatus = 1
		""", (self.k9_profile, this_month), as_dict=True)[0].monthly_minutes or 0

		frappe.db.set_value("K9 Profile", self.k9_profile, "training_hours_this_month", round(monthly_hours / 60, 2))

	def on_cancel(self):
		"""Revert K9 Profile training statistics"""
		self.update_profile_stats()
