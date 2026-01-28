// Copyright (c) 2026, K9SMS and contributors
// For license information, please see license.txt

frappe.ui.form.on('K9 Vehicle', {
	refresh: function(frm) {
		// Add dashboard indicators for maintenance status
		if (frm.doc.next_maintenance_due) {
			const today = frappe.datetime.get_today();
			const due_date = frappe.datetime.str_to_obj(frm.doc.next_maintenance_due);
			const today_date = frappe.datetime.str_to_obj(today);
			const days_until = Math.ceil((due_date - today_date) / (1000 * 60 * 60 * 24));

			if (days_until < 0) {
				frm.dashboard.add_indicator(
					`Maintenance Overdue by ${Math.abs(days_until)} days`,
					'red'
				);
			} else if (days_until <= 7) {
				frm.dashboard.add_indicator(
					`Maintenance Due in ${days_until} days`,
					'orange'
				);
			} else {
				frm.dashboard.add_indicator(
					`Maintenance Due in ${days_until} days`,
					'green'
				);
			}
		}

		// Show K9 compartment status
		if (frm.doc.has_k9_compartment) {
			const safety_features = [];
			if (frm.doc.heat_alarm_installed) {
				safety_features.push('Heat Alarm');
			}
			if (frm.doc.remote_door_release) {
				safety_features.push('Remote Door Release');
			}

			if (safety_features.length > 0) {
				frm.dashboard.add_indicator(
					`K9 Safety Features: ${safety_features.join(', ')}`,
					'blue'
				);
			}
		}

		// Show temperature alert if available
		if (frm.doc.current_temperature) {
			if (frm.doc.current_temperature > 30) {
				frm.dashboard.set_message('High Temperature Alert: ' + frm.doc.current_temperature + '°C', 'red');
			} else if (frm.doc.current_temperature > 25) {
				frm.dashboard.set_message('Warm Temperature: ' + frm.doc.current_temperature + '°C', 'yellow');
			}
		}
	},

	vehicle_type: function(frm) {
		// Auto-set typical vehicle characteristics based on type
		if (frm.doc.vehicle_type === 'Motorcycle') {
			frm.set_value('has_k9_compartment', 0);
		} else if (frm.doc.vehicle_type === 'SUV' || frm.doc.vehicle_type === 'Van') {
			frm.set_value('has_k9_compartment', 1);
		}
	}
});

// List view indicators
frappe.list_link_settings['K9 Vehicle'] = {
	formatters: {
		status: function(value) {
			if (value === 'Active') {
				return [value, 'green'];
			} else if (value === 'Maintenance') {
				return [value, 'orange'];
			} else if (value === 'Retired') {
				return [value, 'grey'];
			}
			return [value, 'grey'];
		}
	}
};
