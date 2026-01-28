// Copyright (c) 2026, K9SMS and contributors
// For license information, please see license.txt

frappe.listview_settings['K9 Feeding Log'] = {
	add_fields: ["k9_profile", "feeding_date", "docstatus"],
	get_indicator: function(doc) {
		if (doc.docstatus === 0) {
			return [__("Draft"), "orange", "docstatus,=,0"];
		} else if (doc.docstatus === 1) {
			return [__("Submitted"), "green", "docstatus,=,1"];
		} else if (doc.docstatus === 2) {
			return [__("Cancelled"), "red", "docstatus,=,2"];
		}
	}
};
