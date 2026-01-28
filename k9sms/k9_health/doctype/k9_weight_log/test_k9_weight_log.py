# -*- coding: utf-8 -*-
from __future__ import unicode_literals

import frappe
from frappe.utils import today, flt
from frappe.tests.utils import FrappeTestCase


class TestK9WeightLog(FrappeTestCase):
	def setUp(self):
		# Create a test K9 Profile
		if not frappe.db.exists("K9 Profile", "TEST-K9-001"):
			k9_profile = frappe.get_doc({
				"doctype": "K9 Profile",
				"k9_name": "Test Dog",
				"call_name": "Testy",
				"breed": "German Shepherd",
				"sex": "Male",
				"microchip_id": "123456789012345",
				"date_of_birth": "2020-01-01",
				"status": "Active",
				"current_weight_kg": 30.0,
				"ideal_weight_kg": 32.0
			})
			k9_profile.insert()
		self.k9_profile = "TEST-K9-001"

	def test_weight_variance_calculation(self):
		"""Test that weight variance is calculated correctly."""
		# Create initial weight log
		log1 = frappe.get_doc({
			"doctype": "K9 Weight Log",
			"k9_profile": self.k9_profile,
			"log_date": today(),
			"weight_kg": 30.0,
			"body_condition_score": 5
		})
		log1.insert()
		log1.submit()

		# Create second weight log with weight gain
		log2 = frappe.get_doc({
			"doctype": "K9 Weight Log",
			"k9_profile": self.k9_profile,
			"log_date": today(),
			"weight_kg": 31.5,
			"body_condition_score": 5
		})
		log2.save()

		# Check calculations
		self.assertEqual(log2.previous_weight_kg, 30.0)
		self.assertEqual(log2.weight_change_kg, 1.5)
		self.assertAlmostEqual(log2.weight_change_percent, 5.0, places=1)

	def test_weight_update_on_profile(self):
		"""Test that K9 Profile weight is updated on submit."""
		log = frappe.get_doc({
			"doctype": "K9 Weight Log",
			"k9_profile": self.k9_profile,
			"log_date": today(),
			"weight_kg": 32.0,
			"body_condition_score": 5
		})
		log.insert()
		log.submit()

		# Check that profile weight was updated
		profile = frappe.get_doc("K9 Profile", self.k9_profile)
		self.assertEqual(profile.current_weight_kg, 32.0)

	def test_body_condition_score_status(self):
		"""Test that weight status is set based on body condition score."""
		log = frappe.get_doc({
			"doctype": "K9 Weight Log",
			"k9_profile": self.k9_profile,
			"log_date": today(),
			"weight_kg": 32.0,
			"body_condition_score": 3  # Underweight
		})
		log.insert()
		log.submit()

		profile = frappe.get_doc("K9 Profile", self.k9_profile)
		self.assertEqual(profile.weight_status, "Underweight")
