// Copyright (c) 2026, K9SMS and contributors
// For license information, please see license.txt

frappe.listview_settings['K9 Diet Plan'] = {
	add_fields: ["k9_profile", "start_date", "end_date", "status", "docstatus"],
	get_indicator: function(doc) {
		if (doc.docstatus === 0) {
			return [__("Draft"), "orange", "docstatus,=,0"];
		} else if (doc.docstatus === 2) {
			return [__("Cancelled"), "red", "docstatus,=,2"];
		} else if (doc.status === "Active") {
			return [__("Active"), "green", "status,=,Active"];
		} else if (doc.status === "Completed") {
			return [__("Completed"), "blue", "status,=,Completed"];
		} else if (doc.status === "Inactive") {
			return [__("Inactive"), "grey", "status,=,Inactive"];
		}
	}
};
