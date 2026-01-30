import frappe
from frappe import _
from frappe.utils import now_datetime, get_datetime, time_diff_in_seconds
import json

@frappe.whitelist()
def get_k9_dashboard_data():
    """Get dashboard data for K9 management"""
    try:
        # Active K9s count
        active_k9s = frappe.db.count("K9 Profile", {"status": "Active"})

        # K9s on medical leave
        medical_leave = frappe.db.count("K9 Profile", {"status": "Medical Leave"})

        # Today's deployments
        today = frappe.utils.today()
        todays_deployments = frappe.db.count("K9 Deployment", {
            "date": today,
            "docstatus": 1
        })

        # Pending certifications
        pending_certs = frappe.db.sql("""
            SELECT COUNT(*) as count
            FROM `tabK9 Certification`
            WHERE status IN ('Expiring Soon', 'Expired')
            AND docstatus = 1
        """, as_dict=True)[0].count

        # Recent incidents
        recent_incidents = frappe.db.count("K9 Incident Report", {
            "creation": [">=", frappe.utils.add_days(today, -7)],
            "docstatus": 1
        })

        return {
            "active_k9s": active_k9s,
            "medical_leave": medical_leave,
            "todays_deployments": todays_deployments,
            "pending_certifications": pending_certs,
            "recent_incidents": recent_incidents
        }
    except Exception as e:
        frappe.log_error(f"K9 Dashboard API Error: {str(e)}")
        return {"error": str(e)}

@frappe.whitelist()
def log_feeding():
    """Mobile API for logging feeding"""
    try:
        data = json.loads(frappe.local.form_dict.data)

        # Validate required fields
        required_fields = ["k9_profile", "feeding_date", "food_item", "actual_amount_grams"]
        for field in required_fields:
            if field not in data:
                frappe.throw(_(f"Missing required field: {field}"))

        # Create feeding log
        feeding_log = frappe.new_doc("K9 Feeding Log")
        feeding_log.k9_profile = data["k9_profile"]
        feeding_log.feeding_date = data["feeding_date"]
        feeding_log.food_item = data["food_item"]
        feeding_log.actual_amount_grams = data["actual_amount_grams"]
        feeding_log.logged_by = frappe.session.user
        feeding_log.notes = data.get("notes", "")

        feeding_log.insert()
        feeding_log.submit()

        return {"success": True, "name": feeding_log.name}

    except Exception as e:
        frappe.log_error(f"K9 Feeding Log API Error: {str(e)}")
        return {"error": str(e)}

@frappe.whitelist(methods=["POST"])
def start_deployment():
    """Start a deployment"""
    try:
        data = json.loads(frappe.local.form_dict.data)

        required_fields = ["k9_profile", "deployment_type", "location"]
        for field in required_fields:
            if field not in data:
                frappe.throw(_(f"Missing required field: {field}"))

        # Check if K9 is available
        k9_status = frappe.db.get_value("K9 Profile", data["k9_profile"], "status")
        if k9_status not in ["Active", "Light Duty"]:
            frappe.throw(_("K9 is not available for deployment"))

        # Create deployment
        deployment = frappe.new_doc("K9 Deployment")
        deployment.k9_profile = data["k9_profile"]
        deployment.deployment_type = data["deployment_type"]
        deployment.location = data["location"]
        deployment.start_time = now_datetime()
        deployment.handler = frappe.session.user
        deployment.notes = data.get("notes", "")

        deployment.insert()

        return {"success": True, "name": deployment.name, "start_time": deployment.start_time}

    except Exception as e:
        frappe.log_error(f"K9 Start Deployment API Error: {str(e)}")
        return {"error": str(e)}

@frappe.whitelist(methods=["POST"])
def end_deployment():
    """End a deployment"""
    try:
        data = json.loads(frappe.local.form_dict.data)

        if "deployment" not in data:
            frappe.throw(_("Missing deployment name"))

        deployment = frappe.get_doc("K9 Deployment", data["deployment"])
        deployment.end_time = now_datetime()

        # Calculate duration
        if deployment.start_time and deployment.end_time:
            diff_seconds = time_diff_in_seconds(deployment.end_time, deployment.start_time)
            deployment.duration_minutes = max(0, int(diff_seconds / 60))

        deployment.outcome = data.get("outcome", "")
        deployment.incident_details = data.get("incident_details", "")
        deployment.use_of_force = data.get("use_of_force", 0)
        deployment.bite_incident = data.get("bite_incident", 0)

        deployment.save()
        deployment.submit()

        return {"success": True, "duration_minutes": deployment.duration_minutes}

    except Exception as e:
        frappe.log_error(f"K9 End Deployment API Error: {str(e)}")
        return {"error": str(e)}

@frappe.whitelist()
def get_k9_emergency_card():
    """Get emergency medical card for a K9 (requires authentication)"""
    try:
        k9_id = frappe.local.form_dict.get("k9_id")
        if not k9_id:
            frappe.throw(_("K9 ID is required"))

        # Audit log access
        frappe.log_error(
            f"Emergency card accessed for K9 ID: {k9_id} by {frappe.session.user}",
            "K9 Emergency Card Access"
        )

        # Find K9 by microchip ID or name
        k9 = frappe.db.get_value("K9 Profile",
            {"microchip_id": k9_id},
            ["name", "call_name", "k9_name", "sex", "color_markings", "current_handler"],
            as_dict=True
        )

        if not k9:
            # Try searching by call name
            k9 = frappe.db.get_value("K9 Profile",
                {"call_name": k9_id},
                ["name", "call_name", "k9_name", "sex", "color_markings", "current_handler"],
                as_dict=True
            )

        if not k9:
            frappe.throw(_("K9 not found"))

        # Get emergency contact from handler
        emergency_contact = ""
        if k9.current_handler:
            emergency_contact = frappe.db.get_value("Employee", k9.current_handler, "cell_number")

        # Get recent medical info (restricted - veterinarians and handlers only)
        user_has_medical_access = frappe.has_permission("K9 Medical Record", "read", doc=None)
        medical_info = None
        if user_has_medical_access:
            medical_info = frappe.db.get_value("K9 Medical Record",
                {"k9_profile": k9.name, "docstatus": 1},
                ["diagnosis", "treatment", "medications"],
                order_by="creation desc",
                as_dict=True
            )

        return {
            "k9_name": k9.call_name or k9.k9_name,
            "registered_name": k9.k9_name,
            "sex": k9.sex,
            "color_markings": k9.color_markings,
            "handler": k9.current_handler,
            "emergency_contact": emergency_contact,
            "medical_conditions": medical_info.diagnosis if medical_info else "",
            "current_medications": medical_info.medications if medical_info else "",
            "last_updated": frappe.utils.now()
        }

    except Exception as e:
        frappe.log_error(f"K9 Emergency Card API Error: {str(e)}")
        return {"error": str(e)}

@frappe.whitelist()
def get_unit_readiness_dashboard():
    """Get unit readiness statistics"""
    try:
        # K9 readiness status
        total_k9s = frappe.db.count("K9 Profile")
        active_k9s = frappe.db.count("K9 Profile", {"status": "Active"})
        ready_k9s = frappe.db.count("K9 Profile", {"status": ["in", ["Active", "Light Duty"]]})

        # Certification status
        valid_certs = frappe.db.count("K9 Certification", {"status": "Valid", "docstatus": 1})
        expiring_certs = frappe.db.count("K9 Certification", {"status": "Expiring Soon", "docstatus": 1})
        expired_certs = frappe.db.count("K9 Certification", {"status": "Expired", "docstatus": 1})

        # Equipment status
        vehicles = frappe.db.count("K9 Vehicle", {"status": "Active"})
        maintenance_due = frappe.db.count("K9 Vehicle", {
            "next_maintenance_due": ["<=", frappe.utils.add_days(frappe.utils.today(), 30)],
            "status": "Active"
        })

        return {
            "k9_readiness": {
                "total": total_k9s,
                "active": active_k9s,
                "ready_for_deployment": ready_k9s,
                "readiness_percentage": round((ready_k9s / total_k9s * 100), 1) if total_k9s > 0 else 0
            },
            "certifications": {
                "valid": valid_certs,
                "expiring_soon": expiring_certs,
                "expired": expired_certs
            },
            "equipment": {
                "active_vehicles": vehicles,
                "maintenance_due": maintenance_due
            }
        }

    except Exception as e:
        frappe.log_error(f"K9 Unit Readiness API Error: {str(e)}")
        return {"error": str(e)}