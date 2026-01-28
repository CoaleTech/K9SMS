// -*- coding: utf-8 -*-
// Copyright (c) 2026, CoaleTech and contributors
// For license information, please see license.txt

frappe.ui.form.on('K9 Weight Log', {
	refresh: function(frm) {
		// Show weight change indicator in the form
		if (frm.doc.weight_change_percent) {
			const change = frm.doc.weight_change_percent;
			const indicator = change > 0 ? '↑' : (change < 0 ? '↓' : '=');
			const color = Math.abs(change) > 5 ? 'red' : (Math.abs(change) > 2 ? 'orange' : 'green');

			frm.dashboard.add_indicator(
				`Weight Change: ${indicator} ${Math.abs(change).toFixed(1)}%`,
				color
			);
		}
	},

	k9_profile: function(frm) {
		// Fetch and display the last known weight when K9 Profile is selected
		if (frm.doc.k9_profile) {
			frappe.db.get_value('K9 Profile', frm.doc.k9_profile, 'current_weight_kg')
				.then(r => {
					if (r.message && r.message.current_weight_kg) {
						frm.set_value('previous_weight_kg', r.message.current_weight_kg);
					}
				});
		}
	}
});
