// Copyright (c) 2026, K9SMS and contributors
// For license information, please see license.txt

frappe.ui.form.on('K9 Feeding Log', {
	refresh: function(frm) {
		// Add dashboard indicator for variance
		if (frm.doc.docstatus === 1 && frm.doc.variance_percent) {
			var variance = Math.abs(frm.doc.variance_percent);
			if (variance > 20) {
				frm.dashboard.add_indicator(
					__('High Variance: {0}%', [frm.doc.variance_percent]),
					'red'
				);
			} else if (variance > 10) {
				frm.dashboard.add_indicator(
					__('Moderate Variance: {0}%', [frm.doc.variance_percent]),
					'orange'
				);
			} else {
				frm.dashboard.add_indicator(
					__('Normal Variance: {0}%', [frm.doc.variance_percent]),
					'green'
				);
			}
		}

		// Show stock entry status if available
		if (frm.doc.stock_entry) {
			frm.dashboard.add_indicator(
				__('Stock Entry Created'),
				'blue'
			);
		}

		// Add custom button to view diet plan
		if (frm.doc.diet_plan && !frm.doc.__islocal) {
			frm.add_custom_button('View Diet Plan', function() {
				frappe.set_route('Form', 'K9 Diet Plan', frm.doc.diet_plan);
			}, __('Actions'));
		}
	},

	k9_profile: function(frm) {
		// When K9 Profile is selected, show loading message
		if (frm.doc.k9_profile) {
			frappe.msgprint(__('Diet plan will be auto-populated based on K9 Profile'));
		}
	},

	planned_amount_grams: function(frm) {
		// If actual amount is not set, use planned amount
		if (frm.doc.planned_amount_grams && !frm.doc.actual_amount_grams) {
			frm.set_value('actual_amount_grams', frm.doc.planned_amount_grams);
		}
		calculate_variance(frm);
	},

	actual_amount_grams: function(frm) {
		calculate_variance(frm);
	}
});

function calculate_variance(frm) {
	// Calculate variance between planned and actual amounts
	if (frm.doc.planned_amount_grams && frm.doc.actual_amount_grams) {
		var variance = frm.doc.actual_amount_grams - frm.doc.planned_amount_grams;
		var variance_percent = 0;
		if (frm.doc.planned_amount_grams > 0) {
			variance_percent = (variance / frm.doc.planned_amount_grams) * 100;
		}

		// Update fields (these will be set on server side during save)
		frm.dashboard.set_message(__('Variance: {0}g ({1}%)', [variance, variance_percent.toFixed(1)]));
	}
}
