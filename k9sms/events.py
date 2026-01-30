import frappe
from frappe import _
from frappe.utils import today, add_days, get_datetime, now_datetime, time_diff_in_seconds
from k9sms.config import (
	CERTIFICATION_EXPIRY_WARNING_DAYS
)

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

class TrainingLog:
    @staticmethod
    def validate_k9_availability(doc, method):
        """Validate that K9 is available for training"""
        k9_status = frappe.db.get_value("K9 Profile", doc.k9_profile, "status")
        if k9_status not in ["Active", "Light Duty", "In Training"]:
            frappe.throw(_("K9 is not available for training"))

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
            elif days_remaining <= CERTIFICATION_EXPIRY_WARNING_DAYS:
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