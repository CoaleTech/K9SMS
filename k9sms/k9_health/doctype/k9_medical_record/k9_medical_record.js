// -*- coding: utf-8 -*-
frappe.ui.form.on('K9 Medical Record', {
	refresh: function(frm) {
		// Add custom button to create vaccination record
		if (frm.doc.visit_type === 'Vaccination') {
			frm.add_custom_button(__('Create Vaccination Record'), function() {
				// This would open a dialog to create a vaccination record
				frappe.msgprint(__('Vaccination record creation feature coming soon'));
			});
		}
	},
	visit_type: function(frm) {
		// Auto-set reason based on visit type if not already set
		if (!frm.doc.reason_for_visit && frm.doc.visit_type) {
			frm.set_value('reason_for_visit', frm.doc.visit_type);
		}
	}
});

// Calculate amount when quantity or rate changes in cost items
frappe.ui.form.on('K9 Medical Cost Item', {
	quantity: function(frm, cdt, cdn) {
		calculate_item_amount(frm, cdt, cdn);
	},
	rate: function(frm, cdt, cdn) {
		calculate_item_amount(frm, cdt, cdn);
	}
});

function calculate_item_amount(frm, cdt, cdn) {
	let row = frappe.get_doc(cdt, cdn);
	if (row.quantity && row.rate) {
		row.amount = row.quantity * row.rate;
		frm.refresh_field('cost_items');
	}
}
