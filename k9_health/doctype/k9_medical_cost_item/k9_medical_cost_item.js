// Copyright (c) 2026, K9SMS and contributors
// For license information, please see license.txt

frappe.ui.form.on('K9 Medical Cost Item', {
	quantity: function(frm) {
		calculate_amount(frm);
	},
	rate: function(frm) {
		calculate_amount(frm);
	}
});

function calculate_amount(frm) {
	let quantity = frm.doc.quantity || 0;
	let rate = frm.doc.rate || 0;
	frm.set_value('amount', quantity * rate);
}
