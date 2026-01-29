import frappe
from frappe import _
from frappe.utils import today, add_days, get_datetime, now_datetime, time_diff_in_seconds

class K9Profile:
    @staticmethod
    def calculate_age(doc, method):
        """Calculate current age and service days for K9 Profile"""
        from datetime import date
        from dateutil.relativedelta import relativedelta

        if doc.date_of_birth:
            today_date = date.today()
            dob = doc.date_of_birth
            if isinstance(dob, str):
                from frappe.utils import getdate
                dob = getdate(dob)
            rd = relativedelta(today_date, dob)
            years = rd.years
            months = rd.months
            if years > 0:
                doc.current_age = f"{years} year{'s' if years != 1 else ''}, {months} month{'s' if months != 1 else ''}"
            else:
                doc.current_age = f"{months} month{'s' if months != 1 else ''}"

        if doc.date_acquired:
            acquired = doc.date_acquired
            if isinstance(acquired, str):
                from frappe.utils import getdate
                acquired = getdate(acquired)
            doc.total_service_days = (date.today() - acquired).days

        if doc.has_value_changed('status'):
            doc.status_changed_on = frappe.utils.today()
            doc.status_changed_by = frappe.session.user

class WeightLog:
    @staticmethod
    def calculate_variance(doc, method):
        """Calculate weight variance for K9 Weight Log"""
        previous_logs = frappe.get_all(
            'K9 Weight Log',
            filters={'k9_profile': doc.k9_profile, 'name': ['!=', doc.name or ''], 'date': ['<', doc.date]},
            fields=['weight_kg'],
            order_by='date desc',
            limit=1
        )

        if previous_logs:
            doc.previous_weight_kg = previous_logs[0].weight_kg
            doc.weight_change_kg = round(doc.weight_kg - doc.previous_weight_kg, 2)
            if doc.previous_weight_kg > 0:
                doc.weight_change_percent = round((doc.weight_change_kg / doc.previous_weight_kg) * 100, 2)

    @staticmethod
    def update_profile_and_alert(doc, method):
        """Update profile weight and create alerts if needed"""
        # Update current weight in profile
        frappe.db.set_value("K9 Profile", doc.k9_profile, "current_weight_kg", doc.weight_kg)

        # Check for significant weight changes
        if abs(doc.weight_change_percent or 0) > 10:
            # Create notification
            frappe.get_doc({
                "doctype": "Notification Log",
                "document_type": "K9 Weight Log",
                "document_name": doc.name,
                "subject": f"Significant Weight Change for {doc.k9_profile}",
                "message": f"Weight change of {doc.weight_change_percent}% detected",
                "type": "Alert"
            }).insert()

class TrainingLog:
    @staticmethod
    def validate_k9_availability(doc, method):
        """Validate that K9 is available for training"""
        k9_status = frappe.db.get_value("K9 Profile", doc.k9_profile, "status")
        if k9_status not in ["Active", "Light Duty", "In Training"]:
            frappe.throw(_("K9 is not available for training"))

    @staticmethod
    def calculate_metrics(doc, method):
        """Calculate training metrics"""
        if doc.start_time and doc.end_time:
            diff_seconds = time_diff_in_seconds(doc.end_time, doc.start_time)
            doc.duration_minutes = max(0, int(diff_seconds / 60))

        if doc.trials_conducted and doc.trials_conducted > 0:
            doc.performance_score = round((doc.trials_successful / doc.trials_conducted) * 100, 2)

        if doc.response_times:
            valid_times = [rt.response_time_seconds for rt in doc.response_times if rt.response_time_seconds]
            if valid_times:
                doc.average_response_time = round(sum(valid_times) / len(valid_times), 2)

    @staticmethod
    def update_profile_stats(doc, method):
        """Update training statistics in K9 profile"""
        # Update total training hours
        total_hours = frappe.db.sql("""
            SELECT SUM(duration_minutes) as total_minutes
            FROM `tabK9 Training Log`
            WHERE k9_profile = %s AND docstatus = 1
        """, (doc.k9_profile,), as_dict=True)[0].total_minutes or 0

        frappe.db.set_value("K9 Profile", doc.k9_profile, "total_training_hours", round(total_hours / 60, 2))

        # Update hours this month
        this_month = frappe.utils.get_first_day(today())
        monthly_hours = frappe.db.sql("""
            SELECT SUM(duration_minutes) as monthly_minutes
            FROM `tabK9 Training Log`
            WHERE k9_profile = %s AND date >= %s AND docstatus = 1
        """, (doc.k9_profile, this_month), as_dict=True)[0].monthly_minutes or 0

        frappe.db.set_value("K9 Profile", doc.k9_profile, "training_hours_this_month", round(monthly_hours / 60, 2))

class Deployment:
    @staticmethod
    def validate_k9_availability(doc, method):
        """Validate that K9 is available for deployment"""
        k9_status = frappe.db.get_value("K9 Profile", doc.k9_profile, "status")
        if k9_status not in ["Active", "Light Duty"]:
            frappe.throw(_("K9 is not available for deployment"))

    @staticmethod
    def calculate_duration(doc, method):
        """Calculate deployment duration"""
        if doc.start_time and doc.end_time:
            diff_seconds = time_diff_in_seconds(doc.end_time, doc.start_time)
            doc.duration_minutes = max(0, int(diff_seconds / 60))

        if doc.use_of_force or doc.bite_incident:
            doc.incident_report_required = 1
        else:
            doc.incident_report_required = 0

    @staticmethod
    def update_profile_stats(doc, method):
        """Update deployment statistics in K9 profile"""
        # Update total deployments
        total_deployments = frappe.db.count("K9 Deployment", {
            "k9_profile": doc.k9_profile,
            "docstatus": 1
        })
        frappe.db.set_value("K9 Profile", doc.k9_profile, "total_deployments", total_deployments)

        # Update total positive alerts and apprehensions
        stats = frappe.db.sql("""
            SELECT
                SUM(positive_alerts) as total_alerts,
                SUM(apprehensions) as total_apprehensions
            FROM `tabK9 Deployment`
            WHERE k9_profile = %s AND docstatus = 1
        """, (doc.k9_profile,), as_dict=True)[0]

        frappe.db.set_value("K9 Profile", doc.k9_profile, "total_positive_alerts", stats.total_alerts or 0)
        frappe.db.set_value("K9 Profile", doc.k9_profile, "total_apprehensions", stats.total_apprehensions or 0)

        # Calculate success rate
        if total_deployments > 0:
            success_rate = round(((stats.total_alerts or 0) / total_deployments) * 100, 2)
            frappe.db.set_value("K9 Profile", doc.k9_profile, "success_rate", success_rate)

class Certification:
    @staticmethod
    def update_status(doc, method):
        """Update certification status based on expiry date"""
        from frappe.utils import date_diff

        if doc.expiry_date:
            days_remaining = date_diff(doc.expiry_date, today())
            doc.days_until_expiry = days_remaining
            if days_remaining < 0:
                doc.status = 'Expired'
            elif days_remaining <= 30:
                doc.status = 'Expiring Soon'
            else:
                doc.status = 'Valid'

    @staticmethod
    def update_profile_status(doc, method):
        """Update certification status in K9 profile"""
        # Update the certification status in the profile's specializations
        specializations = frappe.get_all("K9 Profile Specialization",
            filters={"k9_profile": doc.k9_profile, "specialization": doc.specialization},
            fields=["name"]
        )

        for spec in specializations:
            frappe.db.set_value("K9 Profile Specialization", spec.name, {
                "certified": 1 if doc.status == "Valid" else 0,
                "certification_date": doc.issue_date,
                "certification_expiry": doc.expiry_date
            })

class FeedingLog:
    @staticmethod
    def prefill_from_diet_plan(doc, method):
        """Prefill feeding log from active diet plan"""
        if doc.k9_profile:
            diet_plan = frappe.get_all(
                'K9 Diet Plan',
                filters={'k9_profile': doc.k9_profile, 'is_active': 1, 'effective_from': ['<=', doc.feeding_date]},
                fields=['name', 'primary_food_item', 'daily_amount_grams', 'meals_per_day'],
                order_by='effective_from desc',
                limit=1
            )
            if diet_plan:
                plan = diet_plan[0]
                doc.diet_plan = plan.name
                if not doc.food_item:
                    doc.food_item = plan.primary_food_item
                meals_per_day = plan.meals_per_day or 2
                doc.planned_amount_grams = round(plan.daily_amount_grams / meals_per_day)
                if not doc.actual_amount_grams:
                    doc.actual_amount_grams = doc.planned_amount_grams

    @staticmethod
    def calculate_variance(doc, method):
        """Calculate feeding variance"""
        if doc.planned_amount_grams and doc.actual_amount_grams:
            variance = doc.actual_amount_grams - doc.planned_amount_grams
            doc.variance_grams = variance
            if doc.planned_amount_grams > 0:
                doc.variance_percent = round((variance / doc.planned_amount_grams) * 100, 2)

    @staticmethod
    def create_stock_entry(doc, method):
        """Create stock entry for feeding consumption"""
        # This would integrate with ERPNext inventory
        # For now, just log the feeding
        frappe.logger().info(f"Feeding logged for {doc.k9_profile}: {doc.actual_amount_grams}g of {doc.food_item}")

class MedicalRecord:
    @staticmethod
    def calculate_costs(doc, method):
        """Calculate total medical costs"""
        total = 0
        if doc.cost_items:
            for item in doc.cost_items:
                if item.quantity and item.rate:
                    item.amount = item.quantity * item.rate
                if item.amount:
                    total += item.amount
        doc.total_cost = total

    @staticmethod
    def update_profile(doc, method):
        """Update health status in K9 profile"""
        # Update last vet visit
        frappe.db.set_value("K9 Profile", doc.k9_profile, "last_vet_visit", doc.visit_date)

        # Update health status based on medical record
        if doc.diagnosis and "critical" in doc.diagnosis.lower():
            health_status = "Critical"
        elif doc.diagnosis and "treatment" in doc.diagnosis.lower():
            health_status = "Treatment"
        elif doc.diagnosis and "monitoring" in doc.diagnosis.lower():
            health_status = "Monitoring"
        else:
            health_status = "Healthy"

        frappe.db.set_value("K9 Profile", doc.k9_profile, "health_status", health_status)

class MedicalLeave:
    @staticmethod
    def update_k9_status(doc, method):
        """Update K9 status when medical leave is approved"""
        if doc.workflow_state == "Approved":
            frappe.db.set_value("K9 Profile", doc.k9_profile, "status", "Medical Leave")
        elif doc.workflow_state == "Completed":
            frappe.db.set_value("K9 Profile", doc.k9_profile, "status", "Active")