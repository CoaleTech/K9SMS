// Copyright (c) 2026, K9SMS and contributors
// For license information, please see license.txt

frappe.ui.form.on('K9 Medication Item', {
	refresh: function(frm) {

	},
	medication_name: function(frm, cdt, cdn) {
		// Auto-generate description based on medication details
		const row = locals[cdt][cdn];
		if (row.medication_name && row.dosage && row.frequency) {
			// This can be used for auto-description in parent form
		}
	},
	duration_days: function(frm, cdt, cdn) {
		// Validate duration is positive
		const row = locals[cdt][cdn];
		if (row.duration_days && row.duration_days < 0) {
			frappe.msgbox("Duration (Days) cannot be negative");
			frappe.model.set_value(cdt, cdn, "duration_days", 0);
		}
	}
});
