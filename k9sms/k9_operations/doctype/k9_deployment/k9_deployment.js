// -*- coding: utf-8 -*-
// K9 Deployment Client Script

frappe.ui.form.on('K9 Deployment', {
	refresh: function(frm) {
		// Add visual indicator for incident report requirement
		if (frm.doc.incident_report_required) {
			frm.dashboard.add_indicator('Incident Report Required', 'red');
		} else if (frm.doc.use_of_force || frm.doc.bite_incident) {
			frm.dashboard.add_indicator('Use of Force/Bite Incident', 'orange');
		} else {
			frm.dashboard.add_indicator('Normal Deployment', 'green');
		}

		// Show duration indicator
		if (frm.doc.duration_minutes) {
			const hours = Math.floor(frm.doc.duration_minutes / 60);
			const mins = frm.doc.duration_minutes % 60;
			const duration_text = hours > 0 ? `${hours}h ${mins}m` : `${mins}m`;
			frm.dashboard.add_indicator(`Duration: ${duration_text}`, 'blue');
		}

		// Add button to create incident report if needed
		if (frm.doc.incident_report_required && frm.doc.docstatus === 1) {
			frm.add_custom_button('Create Incident Report', () => {
				frappe.new_doc('K9 Incident Report', {
					k9_profile: frm.doc.k9_profile,
					incident_date: frappe.datetime.now_datetime(),
					incident_type: frm.doc.bite_incident ? 'Bite Incident' : 'Use of Force',
					location: frm.doc.location,
					related_deployment: frm.doc.name
				});
			}, 'Actions');
		}
	},

	end_datetime: function(frm) {
		// Auto-calculate duration when end datetime is set
		if (frm.doc.start_datetime && frm.doc.end_datetime) {
			const start = new Date(frm.doc.start_datetime);
			const end = new Date(frm.doc.end_datetime);
			const diff_ms = end - start;
			const duration_minutes = Math.max(0, Math.floor(diff_ms / 60000));
			frm.set_value('duration_minutes', duration_minutes);
		}
	},

	use_of_force: function(frm) {
		check_incident_flags(frm);
	},

	bite_incident: function(frm) {
		check_incident_flags(frm);
	}
});

function check_incident_flags(frm) {
	// Update incident_report_required based on flags
	if (frm.doc.use_of_force || frm.doc.bite_incident) {
		frm.set_value('incident_report_required', 1);
		frm.dashboard.add_indicator('Incident Report Required', 'red');
	} else {
		frm.set_value('incident_report_required', 0);
		frm.dashboard.clear_indicator();
	}
}
