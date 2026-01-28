// Copyright (c) 2026, CoaleTech and contributors
// For license information, please see license.txt

frappe.ui.form.on('K9 Incident Report', {
    refresh: function(frm) {
        // Add workflow status indicator
        if (frm.doc.workflow_state) {
            frm.dashboard.add_indicator(
                __('Status: {0}', [frm.doc.workflow_state]),
                frm.doc.workflow_state === 'Closed' ? 'green' :
                frm.doc.workflow_state === 'Rejected' ? 'red' : 'blue'
            );
        }

        // Add critical incident indicator
        if (frm.doc.incident_type) {
            const critical_incidents = ['Use of Force', 'Bite Incident', 'K9 Injury', 'K9 Death'];
            if (critical_incidents.includes(frm.doc.incident_type)) {
                frm.dashboard.add_indicator(
                    __('Critical Incident'),
                    'red'
                );
            }
        }

        // Show handler contact info if available
        if (frm.doc.handler && !frm.doc.__islocal) {
            frappe.db.get_value('Employee', frm.doc.handler, ['cell_number', 'personal_email'])
                .then(r => {
                    if (r.message) {
                        const contact_info = [];
                        if (r.message.cell_number) contact_info.push(r.message.cell_number);
                        if (r.message.personal_email) contact_info.push(r.message.personal_email);

                        if (contact_info.length > 0) {
                            frm.dashboard.add_indicator(
                                __('Handler Contact: {0}', [contact_info.join(' / ')]),
                                'blue'
                            );
                        }
                    }
                });
        }

        // Add custom button for copying to clipboard (when submitted)
        if (frm.doc.docstatus === 1 && !frm.is_new()) {
            frm.add_custom_button(__('Copy Summary'), function() {
                const summary = frm.get_incident_summary();
                frappe.utils.copy_to_clipboard(summary);
                frappe.msgprint(__('Incident summary copied to clipboard'));
            }, __('Actions'));
        }
    },

    incident_type: function(frm) {
        // Update critical incident indicator when incident type changes
        frm.refresh();

        // Set immediate actions description based on incident type
        if (frm.doc.incident_type) {
            const critical_incidents = ['Use of Force', 'Bite Incident', 'K9 Injury', 'K9 Death'];
            if (critical_incidents.includes(frm.doc.incident_type)) {
                frm.dashboard.set_message(
                    __('This is a critical incident type. Please ensure all details are accurately documented.'),
                    'yellow'
                );
            }
        }
    },

    k9_profile: function(frm) {
        // Auto-fill handler when K9 Profile is selected
        if (frm.doc.k9_profile) {
            frappe.db.get_value('K9 Profile', frm.doc.k9_profile, ['current_handler'])
                .then(r => {
                    if (r.message && r.message.current_handler) {
                        frm.set_value('handler', r.message.current_handler);
                    }
                });
        }
    }
});

// K9 Incident Party child table
frappe.ui.form.on('K9 Incident Party', {
    party_type: function(frm, cdt, cdn) {
        const row = locals[cdt][cdn];
        // Show/hide contact info field based on party type
        if (row.party_type === 'Officer') {
            // Officers typically have badge numbers
            frappe.model.set_value(cdt, cdn, 'description', 'Badge #: ');
        }
    }
});

// K9 Incident Action child table
frappe.ui.form.on('K9 Incident Action', {
    status: function(frm, cdt, cdn) {
        const row = locals[cdt][cdn];
        // Auto-set completion date when status is changed to Completed
        if (row.status === 'Completed' && !row.completion_date) {
            frappe.model.set_value(cdt, cdn, 'completion_date', frappe.datetime.get_today());
        }
        // Clear completion date if status is not Completed
        if (row.status !== 'Completed' && row.completion_date) {
            frappe.model.set_value(cdt, cdn, 'completion_date', '');
        }
    }
});

// Extend form with custom method
frappe.ui.form.on('K9 Incident Report', {
    get_incident_summary: function() {
        const frm = this;
        let summary = `K9 INCIDENT REPORT\n`;
        summary += `==================\n`;
        summary += `Report Number: ${frm.doc.name}\n`;
        summary += `K9: ${frm.doc.k9_profile}\n`;
        summary += `Handler: ${frm.doc.handler || 'N/A'}\n`;
        summary += `Incident Date: ${frm.doc.incident_date}\n`;
        summary += `Incident Time: ${frm.doc.incident_time || 'N/A'}\n`;
        summary += `Incident Type: ${frm.doc.incident_type}\n`;
        summary += `Location: ${frm.doc.location}\n`;
        if (frm.doc.description) {
            summary += `\nDESCRIPTION:\n${frm.doc.description}\n`;
        }
        if (frm.doc.police_report_number) {
            summary += `\nPolice Report #: ${frm.doc.police_report_number}\n`;
        }
        if (frm.doc.case_number) {
            summary += `Case #: ${frm.doc.case_number}\n`;
        }
        return summary;
    }
});
