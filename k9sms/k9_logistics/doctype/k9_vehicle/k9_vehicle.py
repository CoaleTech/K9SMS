# Copyright (c) 2026, K9SMS and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import today, add_days, getdate


class K9Vehicle(Document):
	pass


@frappe.whitelist()
def check_maintenance_due():
	"""Check for vehicles with maintenance due or overdue"""
	vehicles = frappe.get_all("K9 Vehicle",
		filters={"status": "Active"},
		fields=["name", "vehicle_id", "next_maintenance_due"]
	)

	overdue = []
	due_soon = []

	today_date = getdate(today())

	for vehicle in vehicles:
		if vehicle.next_maintenance_due:
			due_date = getdate(vehicle.next_maintenance_due)
			days_until = (due_date - today_date).days

			if days_until < 0:
				overdue.append({
					"vehicle": vehicle.vehicle_id,
					"days_overdue": abs(days_until)
				})
			elif days_until <= 7:
				due_soon.append({
					"vehicle": vehicle.vehicle_id,
					"days_until_due": days_until
				})

	return {
		"overdue": overdue,
		"due_soon": due_soon
	}
