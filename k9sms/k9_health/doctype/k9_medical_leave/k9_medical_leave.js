// Copyright (c) 2026, CoaleTech and contributors
// For license information, please see license.txt

frappe.ui.form.on('K9 Medical Leave', {
	refresh: function(frm) {
		// Show workflow state indicator if available
		if (frm.doc.workflow_state) {
			frm.dashboard.add_indicator(
				__('Status: {0}', [frm.doc.workflow_state]),
				'blue'
			);
		}

		// Add custom button for handlers to quickly request leave
		if (frm.doc.docstatus === 0 && frappe.user.has_role('K9 Handler')) {
			frm.add_custom_button(__('Set Active Diet Plan'), function() {
				// This could be enhanced to fetch the active diet plan
				frappe.msginfo(__('This feature will automatically pre-fill diet information when diet plans are implemented.'));
			});
		}
	},

	k9_profile: function(frm) {
		// Auto-fill veterinary provider if K9 has a preferred one
		if (frm.doc.k9_profile) {
			frappe.call({
				method: 'frappe.client.get_value',
				args: {
					doctype: 'K9 Profile',
					fieldname: 'name',
					value: frm.doc.k9_profile,
					fields: ['home_kennel', 'status']
				},
				callback: function(r) {
					if (r.message) {
						// Could set default veterinary provider based on kennel
						// This is a placeholder for future enhancement
					}
				}
			});
		}
	},

	from_date: function(frm) {
		// Calculate duration if to_date is set
		if (frm.doc.from_date && frm.doc.to_date) {
			calculate_duration(frm);
		}
	},

	to_date: function(frm) {
		// Calculate duration
		if (frm.doc.from_date && frm.doc.to_date) {
			calculate_duration(frm);
		}
	}
});

function calculate_duration(frm) {
	var from_date = frappe.datetime.str_to_obj(frm.doc.from_date);
	var to_date = frappe.datetime.str_to_obj(frm.doc.to_date);
	var diff_time = Math.abs(to_date - from_date);
	var diff_days = Math.ceil(diff_time / (1000 * 60 * 60 * 24));

	if (diff_days > 0) {
		frm.dashboard.add_indicator(
			__('Duration: {0} days', [diff_days]),
			diff_days > 30 ? 'red' : (diff_days > 14 ? 'orange' : 'green')
		);
	}
}
