// Copyright (c) 2026, K9SMS and contributors
// For license information, please see license.txt

frappe.ui.form.on('K9 Diet Plan', {
	refresh: function(frm) {
		// Add status indicator
		if (frm.doc.docstatus === 1) {
			if (frm.doc.status === 'Active') {
				frm.dashboard.add_indicator(__('Active'), 'green');
			} else if (frm.doc.status === 'Completed') {
				frm.dashboard.add_indicator(__('Completed'), 'blue');
			} else if (frm.doc.status === 'Inactive') {
				frm.dashboard.add_indicator(__('Inactive'), 'orange');
			}
		}

		// Add custom button to view feeding logs
		if (frm.doc.k9_profile && frm.doc.docstatus === 1) {
			frm.add_custom_button('View Feeding Logs', function() {
				frappe.set_route('List', 'K9 Feeding Log', {
					'diet_plan': frm.doc.name
				});
			}, __('Actions'));
		}

		// Add custom button to create feeding log
		if (frm.doc.k9_profile && frm.doc.docstatus === 1 && frm.doc.status === 'Active') {
			frm.add_custom_button('Create Feeding Log', function() {
				frappe.new_doc('K9 Feeding Log', {
					'k9_profile': frm.doc.k9_profile,
					'diet_plan': frm.doc.name,
					'feeding_date': frappe.datetime.get_today()
				});
			}, __('Actions'));
		}
	},

	start_date: function(frm) {
		// Update status based on start date
		update_status_from_dates(frm);
	},

	end_date: function(frm) {
		// Update status based on end date
		update_status_from_dates(frm);
	}
});

function update_status_from_dates(frm) {
	// Auto-update status based on dates
	if (frm.doc.start_date && frm.doc.end_date) {
		var today = frappe.datetime.get_today();
		var start_date = frappe.datetime.str_to_obj(frm.doc.start_date);
		var end_date = frappe.datetime.str_to_obj(frm.doc.end_date);
		var today_obj = frappe.datetime.str_to_obj(today);

		if (end_date < today_obj) {
			frm.set_value('status', 'Completed');
		} else if (start_date <= today_obj) {
			frm.set_value('status', 'Active');
		} else {
			frm.set_value('status', 'Inactive');
		}
	}
}
