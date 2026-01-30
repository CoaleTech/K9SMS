# -*- coding: utf-8 -*-
from __future__ import unicode_literals

import frappe


def check_app_permission():
	"""Check if user has permission to access K9SMS app.

	Users with any K9 role can access the app.
	"""
	has_k9_role = False

	k9_roles = [
		"K9 System Manager",
		"K9 Unit Commander",
		"K9 Training Supervisor",
		"K9 Veterinarian",
		"K9 Quartermaster",
		"K9 Handler",
		"K9 Kennel Technician",
		"K9 Legal",
		"K9 Auditor",
		"Administrator",
		"System Manager"
	]

	user_roles = frappe.get_roles()
	for role in user_roles:
		if role in k9_roles:
			has_k9_role = True
			break

	return has_k9_role or frappe.session.user == "Administrator"
