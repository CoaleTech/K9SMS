# -*- coding: utf-8 -*-
from __future__ import unicode_literals

import frappe


def before_install():
	"""Execute before K9SMS installation."""
	pass


def after_install():
	"""Execute after K9SMS installation.

	Note: Default data (K9 Specializations, Breeds, Vaccine Types) is now
	loaded via fixtures in the fixtures/ directory. This follows Frappe's
	best practices for distributing default data with apps.
	"""
	frappe.msgprint(_("K9 Management System installed successfully!"))
