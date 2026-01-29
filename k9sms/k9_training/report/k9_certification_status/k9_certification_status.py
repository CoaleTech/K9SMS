# Copyright (c) 2024, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def execute(filters=None):
	"""Return columns and data for K9 Certification Status Report"""

	columns = [
		{
			"fieldname": "k9_profile",
			"label": _("K9 Profile"),
			"fieldtype": "Link",
			"options": "K9 Profile",
			"width": 150
		},
		{
			"fieldname": "call_name",
			"label": _("Call Name"),
			"fieldtype": "Data",
			"width": 120
		},
		{
			"fieldname": "specialization",
			"label": _("Specialization"),
			"fieldtype": "Link",
			"options": "K9 Specialization",
			"width": 150
		},
		{
			"fieldname": "certification_date",
			"label": _("Certification Date"),
			"fieldtype": "Date",
			"width": 120
		},
		{
			"fieldname": "expiry_date",
			"label": _("Expiry Date"),
			"fieldtype": "Date",
			"width": 120
		},
		{
			"fieldname": "days_until_expiry",
			"label": _("Days Until Expiry"),
			"fieldtype": "Int",
			"width": 120
		},
		{
			"fieldname": "status",
			"label": _("Status"),
			"fieldtype": "Data",
			"width": 120
		},
		{
			"fieldname": "certified_by",
			"label": _("Certified By"),
			"fieldtype": "Link",
			"options": "User",
			"width": 150
		}
	]

	data = get_data(filters)

	return columns, data


def get_data(filters):
	"""Get data for the report"""

	conditions = []
	values = {}

	if filters.get("k9_profile"):
		conditions.append("cert.k9_profile = %(k9_profile)s")
		values["k9_profile"] = filters["k9_profile"]

	if filters.get("specialization"):
		conditions.append("cert.specialization = %(specialization)s")
		values["specialization"] = filters["specialization"]

	if filters.get("status"):
		conditions.append("cert.status = %(status)s")
		values["status"] = filters["status"]

	if filters.get("from_date"):
		conditions.append("cert.certification_date >= %(from_date)s")
		values["from_date"] = filters["from_date"]

	if filters.get("to_date"):
		conditions.append("cert.certification_date <= %(to_date)s")
		values["to_date"] = filters["to_date"]

	condition_str = " AND ".join(conditions) if conditions else "1=1"

	data = frappe.db.sql("""
		SELECT
			cert.k9_profile,
			k9.call_name,
			cert.specialization,
			cert.certification_date,
			cert.expiry_date,
			cert.days_until_expiry,
			cert.status,
			cert.certified_by
		FROM `tabK9 Certification` cert
		INNER JOIN `tabK9 Profile` k9 ON k9.name = cert.k9_profile
		WHERE {condition_str}
		ORDER BY cert.expiry_date ASC
	""".format(condition_str=condition_str), values, as_dict=True)

	return data


def get_filters():
	"""Return filters for the report"""

	return [
		{
			"fieldname": "k9_profile",
			"label": _("K9 Profile"),
			"fieldtype": "Link",
			"options": "K9 Profile"
		},
		{
			"fieldname": "specialization",
			"label": _("Specialization"),
			"fieldtype": "Link",
			"options": "K9 Specialization"
		},
		{
			"fieldname": "status",
			"label": _("Status"),
			"fieldtype": "Select",
			"options": "\nValid\nExpiring Soon\nExpired"
		},
		{
			"fieldname": "from_date",
			"label": _("From Date"),
			"fieldtype": "Date"
		},
		{
			"fieldname": "to_date",
			"label": _("To Date"),
			"fieldtype": "Date"
		}
	]