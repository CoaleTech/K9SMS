// Copyright (c) 2026, CoaleTech and contributors
// For license information, please see license.txt

frappe.listview_settings['K9 Incident Report'] = {
    add_fields: ['workflow_state', 'incident_type', 'incident_date'],
    get_indicator: function(doc) {
        // Workflow status indicators
        if (doc.workflow_state === 'Closed') {
            return [__('Closed'), 'green', 'workflow_state,=,Closed'];
        } else if (doc.workflow_state === 'Rejected') {
            return [__('Rejected'), 'red', 'workflow_state,=,Rejected'];
        } else if (doc.workflow_state === 'Pending Legal Review') {
            return [__('Pending Legal'), 'orange', 'workflow_state,=,Pending Legal Review'];
        } else if (doc.workflow_state === 'Pending Commander Review') {
            return [__('Pending Review'), 'yellow', 'workflow_state,=,Pending Commander Review'];
        } else if (doc.docstatus === 0) {
            return [__('Draft'), 'grey', 'docstatus,=,0'];
        }
    },
    onload: function(listview) {
        // Add filter for critical incidents
        const critical_incidents = ['Use of Force', 'Bite Incident', 'K9 Injury', 'K9 Death'];
    }
};
