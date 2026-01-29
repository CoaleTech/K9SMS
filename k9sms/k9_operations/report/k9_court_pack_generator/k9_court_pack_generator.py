# Copyright (c) 2024, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def execute(filters=None):
	"""Return columns and data for K9 Court Pack Generator Report"""

	if not filters.get("k9_profile"):
		frappe.throw(_("Please select a K9 Profile to generate court pack"))

	columns = [
		{
			"fieldname": "section",
			"label": _("Section"),
			"fieldtype": "Data",
			"width": 200
		},
		{
			"fieldname": "detail",
			"label": _("Detail"),
			"fieldtype": "Data",
			"width": 400
		}
	]

	data = get_court_pack_data(filters["k9_profile"])

	return columns, data


def get_court_pack_data(k9_profile_name):
	"""Generate court pack data for the specified K9 profile"""

	k9 = frappe.get_doc("K9 Profile", k9_profile_name)

	data = []

	# Basic Information
	data.append({"section": "K9 Basic Information", "detail": ""})
	data.append({"section": "Call Name", "detail": k9.call_name or ""})
	data.append({"section": "Official Name", "detail": k9.official_name or ""})
	data.append({"section": "Breed", "detail": k9.breed or ""})
	data.append({"section": "Date of Birth", "detail": k9.date_of_birth or ""})
	data.append({"section": "Current Age", "detail": k9.current_age or ""})
	data.append({"section": "Gender", "detail": k9.gender or ""})
	data.append({"section": "Color/Markings", "detail": k9.color_markings or ""})
	data.append({"section": "Microchip Number", "detail": k9.microchip_number or ""})
	data.append({"section": "Current Status", "detail": k9.status or ""})

	# Handler Information
	data.append({"section": "", "detail": ""})
	data.append({"section": "Handler Information", "detail": ""})
	data.append({"section": "Current Handler", "detail": k9.current_handler or ""})
	data.append({"section": "Handler Assignment Date", "detail": k9.handler_assignment_date or ""})

	# Training & Certification
	data.append({"section": "", "detail": ""})
	data.append({"section": "Training & Certification", "detail": ""})

	specializations = frappe.get_all("K9 Profile Specialization",
		filters={"parent": k9_profile_name},
		fields=["specialization"])

	if specializations:
		spec_list = [s.specialization for s in specializations]
		data.append({"section": "Specializations", "detail": ", ".join(spec_list)})
	else:
		data.append({"section": "Specializations", "detail": "None"})

	certifications = frappe.get_all("K9 Certification",
		filters={"k9_profile": k9_profile_name, "status": "Valid"},
		fields=["specialization", "certification_date", "expiry_date"])

	if certifications:
		for cert in certifications:
			data.append({
				"section": f"Certification - {cert.specialization}",
				"detail": f"Certified: {cert.certification_date}, Expires: {cert.expiry_date}"
			})
	else:
		data.append({"section": "Active Certifications", "detail": "None"})

	# Health Information
	data.append({"section": "", "detail": ""})
	data.append({"section": "Health Information", "detail": ""})
	data.append({"section": "Last Medical Check", "detail": k9.last_medical_check or ""})
	data.append({"section": "Next Vaccination Due", "detail": k9.next_vaccination_due or ""})
	data.append({"section": "Dietary Restrictions", "detail": k9.dietary_restrictions or ""})

	# Recent Incidents
	data.append({"section": "", "detail": ""})
	data.append({"section": "Recent Incident History", "detail": ""})

	incidents = frappe.get_all("K9 Incident Report",
		filters={"k9_profile": k9_profile_name},
		fields=["incident_date", "incident_type", "location", "status"],
		order_by="incident_date desc",
		limit=5)

	if incidents:
		for incident in incidents:
			data.append({
				"section": f"Incident - {incident.incident_date}",
				"detail": f"{incident.incident_type} at {incident.location} ({incident.status})"
			})
	else:
		data.append({"section": "Recent Incidents", "detail": "None"})

	# Deployment Statistics
	data.append({"section": "", "detail": ""})
	data.append({"section": "Deployment Statistics", "detail": ""})

	deployment_count = frappe.db.count("K9 Deployment",
		filters={"k9_profile": k9_profile_name, "docstatus": 1})

	data.append({"section": "Total Deployments", "detail": str(deployment_count)})

	# Recent Deployments
	recent_deployments = frappe.get_all("K9 Deployment",
		filters={"k9_profile": k9_profile_name, "docstatus": 1},
		fields=["deployment_date", "purpose", "location"],
		order_by="deployment_date desc",
		limit=3)

	if recent_deployments:
		for deployment in recent_deployments:
			data.append({
				"section": f"Recent Deployment - {deployment.deployment_date}",
				"detail": f"{deployment.purpose} at {deployment.location}"
			})

	return data


def get_filters():
	"""Return filters for the report"""

	return [
		{
			"fieldname": "k9_profile",
			"label": _("K9 Profile"),
			"fieldtype": "Link",
			"options": "K9 Profile",
			"reqd": 1
		}
	]