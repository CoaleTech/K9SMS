import frappe
from frappe import _
from frappe.utils import today, add_days, get_datetime, now_datetime
from k9sms.config import (
	CERTIFICATION_EXPIRY_WARNING_DAYS,
	CERTIFICATION_EXPIRY_CRITICAL_DAYS,
	VACCINATION_REMINDER_DAYS,
	WEIGHT_ALERT_KG,
	WEIGHT_TREND_MIN_LOGS,
	WEIGHT_TREND_DAYS,
	TRAINING_COMPLIANCE_DAYS
)

def check_certification_expiry():
    """Check for expiring K9 certifications and send notifications"""
    try:
        # Get certifications expiring in next 30 days
        expiring_certs = frappe.db.sql("""
            SELECT name, k9_profile, specialization, expiry_date, days_until_expiry
            FROM `tabK9 Certification`
            WHERE status IN ('Valid', 'Expiring Soon')
            AND expiry_date <= %s
            AND docstatus = 1
        """, (add_days(today(), CERTIFICATION_EXPIRY_WARNING_DAYS),), as_dict=True)

        for cert in expiring_certs:
            # Update status if needed
            if cert.days_until_expiry <= 0:
                frappe.db.set_value("K9 Certification", cert.name, "status", "Expired")
            elif cert.days_until_expiry <= CERTIFICATION_EXPIRY_WARNING_DAYS:
                frappe.db.set_value("K9 Certification", cert.name, "status", "Expiring Soon")

        # Frappe handles transaction commits automatically

        if expiring_certs:
            frappe.logger().info(f"Updated {len(expiring_certs)} K9 certifications with expiry status")

    except Exception as e:
        frappe.log_error(f"K9 Certification Expiry Check Error: {str(e)}")

def send_vaccination_reminders():
    """Send reminders for upcoming vaccinations"""
    try:
        # Get K9s with vaccinations due in next 7 days
        due_vaccinations = frappe.db.sql("""
            SELECT name, call_name, next_vaccination_due
            FROM `tabK9 Profile`
            WHERE next_vaccination_due <= %s
            AND next_vaccination_due >= %s
            AND status = 'Active'
        """, (add_days(today(), VACCINATION_REMINDER_DAYS), today()), as_dict=True)

        for k9 in due_vaccinations:
            # Create notification (this will trigger the notification system)
            frappe.get_doc({
                "doctype": "Notification Log",
                "document_type": "K9 Profile",
                "document_name": k9.name,
                "subject": f"Vaccination Due for {k9.call_name}",
                "message": f"Vaccination is due on {k9.next_vaccination_due}",
                "for_user": "",  # Will be sent to recipients defined in notification
                "type": "Alert"
            }).insert()

        if due_vaccinations:
            frappe.logger().info(f"Sent vaccination reminders for {len(due_vaccinations)} K9s")

    except Exception as e:
        frappe.log_error(f"K9 Vaccination Reminder Error: {str(e)}")

def check_stock_levels():
    """Check stock levels for K9 supplies and create alerts"""
    try:
        # This would integrate with ERPNext inventory
        # For now, just log that the task ran
        frappe.logger().info("K9 Stock Level Check - Task executed")

        # TODO: Implement actual stock checking logic
        # - Check food inventory levels
        # - Check medical supply levels
        # - Check equipment inventory
        # - Create purchase requests if needed

    except Exception as e:
        frappe.log_error(f"K9 Stock Level Check Error: {str(e)}")

def update_medical_leave_status():
    """Update status of K9s on medical leave"""
    try:
        # Get medical leave records that have ended
        ended_leaves = frappe.db.sql("""
            SELECT name, k9_profile, end_date
            FROM `tabK9 Medical Leave`
            WHERE status = 'Active'
            AND end_date < %s
            AND docstatus = 1
        """, (today(),), as_dict=True)

        for leave in ended_leaves:
            # Update medical leave status
            frappe.db.set_value("K9 Medical Leave", leave.name, "status", "Completed")

            # Update K9 status back to Active (or previous status)
            # This would need more complex logic to determine appropriate status
            k9_profile = frappe.get_doc("K9 Profile", leave.k9_profile)
            if k9_profile.status == "Medical Leave":
                k9_profile.status = "Active"
                k9_profile.save()

        # Frappe handles transaction commits automatically

        if ended_leaves:
            frappe.logger().info(f"Completed {len(ended_leaves)} medical leave records")

    except Exception as e:
        frappe.log_error(f"K9 Medical Leave Status Update Error: {str(e)}")

def analyze_weight_trends():
    """Analyze weekly weight trends for health monitoring"""
    try:
        # Get K9s with weight logs in the last week
        recent_weights = frappe.db.sql("""
            SELECT k9_profile, COUNT(*) as log_count,
                   AVG(weight_kg) as avg_weight,
                   MIN(weight_kg) as min_weight,
                   MAX(weight_kg) as max_weight
            FROM `tabK9 Weight Log`
            WHERE date >= %s
            AND docstatus = 1
            GROUP BY k9_profile
            HAVING log_count >= WEIGHT_TREND_MIN_LOGS
        """, (add_days(today(), -WEIGHT_TREND_DAYS),), as_dict=True)

        for weight_data in recent_weights:
            # Check for concerning trends
            weight_range = weight_data.max_weight - weight_data.min_weight
            if weight_range > WEIGHT_ALERT_KG:  # More than 2kg variation
                # Create alert
                frappe.get_doc({
                    "doctype": "Notification Log",
                    "document_type": "K9 Profile",
                    "document_name": weight_data.k9_profile,
                    "subject": f"Weight Variation Alert for {weight_data.k9_profile}",
                    "message": f"Weight variation of {weight_range}kg detected in the last week",
                    "type": "Alert"
                }).insert()

        if recent_weights:
            frappe.logger().info(f"Analyzed weight trends for {len(recent_weights)} K9s")

    except Exception as e:
        frappe.log_error(f"K9 Weight Trend Analysis Error: {str(e)}")

def generate_training_compliance_report():
    """Generate monthly training compliance report"""
    try:
        # Calculate training compliance for the past month
        last_month = add_days(today(), -TRAINING_COMPLIANCE_DAYS)

        compliance_data = frappe.db.sql("""
            SELECT
                k9_profile,
                COUNT(*) as sessions_count,
                AVG(performance_score) as avg_performance,
                SUM(duration_minutes) as total_training_minutes
            FROM `tabK9 Training Log`
            WHERE date >= %s
            AND docstatus = 1
            GROUP BY k9_profile
        """, (last_month,), as_dict=True)

        # Generate summary report
        total_k9s = frappe.db.count("K9 Profile", {"status": ["in", ["Active", "Light Duty"]]})
        trained_k9s = len(compliance_data)
        compliance_rate = (trained_k9s / total_k9s * 100) if total_k9s > 0 else 0

        # Log the report
        frappe.logger().info(f"Monthly Training Compliance Report: {compliance_rate:.1f}% ({trained_k9s}/{total_k9s} K9s trained)")

        # TODO: Create actual report document or send email summary

    except Exception as e:
        frappe.log_error(f"K9 Training Compliance Report Error: {str(e)}")