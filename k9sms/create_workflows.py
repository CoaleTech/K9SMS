import frappe
from frappe import _

def create_k9_roles():
    frappe.init(site="coale", sites_path="/Users/mac/ERPNext/coale_v16/sites")
    frappe.connect()

    roles = [
        {
            "role_name": "K9 System Manager",
            "desk_access": 1,
            "description": "Full system administration access",
            "permissions": ["read", "write", "create", "delete", "submit", "cancel", "amend", "report", "import", "export", "print", "share"]
        },
        {
            "role_name": "K9 Unit Commander",
            "desk_access": 1,
            "description": "Unit leadership with approval authority",
            "permissions": ["read", "write", "create", "submit", "cancel", "report", "export", "print"]
        },
        {
            "role_name": "K9 Veterinarian",
            "desk_access": 1,
            "description": "Medical and health management access",
            "permissions": ["read", "write", "create", "submit", "report", "export", "print"]
        },
        {
            "role_name": "K9 Handler",
            "desk_access": 1,
            "description": "Field handler with access to assigned K9s and logging",
            "permissions": ["read", "write", "create"]
        },
        {
            "role_name": "K9 Legal",
            "desk_access": 1,
            "description": "Legal review access for incidents and court documentation",
            "permissions": ["read", "write", "report", "export", "print"]
        }
    ]

    for role_data in roles:
        if not frappe.db.exists("Role", role_data["role_name"]):
            role = frappe.new_doc("Role")
            role.role_name = role_data["role_name"]
            role.desk_access = role_data["desk_access"]
            role.description = role_data["description"]
            role.insert()
            frappe.db.commit()
            print(f"Created role: {role_data['role_name']}")

    frappe.destroy()

def create_k9_workflows():
    frappe.init(site="coale", sites_path="/Users/mac/ERPNext/coale_v16/sites")
    frappe.connect()

    # K9 Incident Report Workflow
    if not frappe.db.exists("Workflow", "K9 Incident Report Workflow"):
        workflow = frappe.new_doc("Workflow")
        workflow.name = "K9 Incident Report Workflow"
        workflow.document_type = "K9 Incident Report"
        workflow.is_active = 1
        workflow.workflow_state_field = "workflow_state"

        # Add states
        workflow.append("states", {
            "state": "Draft",
            "doc_status": 0,
            "allow_edit": "K9 Handler"
        })
        workflow.append("states", {
            "state": "Pending Commander Review",
            "doc_status": 0,
            "allow_edit": "K9 Unit Commander"
        })
        workflow.append("states", {
            "state": "Pending Legal Review",
            "doc_status": 0,
            "allow_edit": "K9 Legal"
        })
        workflow.append("states", {
            "state": "Closed",
            "doc_status": 1,
            "allow_edit": ""
        })
        workflow.append("states", {
            "state": "Rejected",
            "doc_status": 0,
            "allow_edit": "K9 Handler"
        })

        # Add transitions
        workflow.append("transitions", {
            "state": "Draft",
            "action": "Submit for Review",
            "next_state": "Pending Commander Review",
            "allowed": "K9 Handler"
        })
        workflow.append("transitions", {
            "state": "Pending Commander Review",
            "action": "Approve",
            "next_state": "Pending Legal Review",
            "allowed": "K9 Unit Commander",
            "condition": "doc.incident_type in ['Use of Force', 'Bite Incident', 'K9 Injury']"
        })
        workflow.append("transitions", {
            "state": "Pending Commander Review",
            "action": "Approve and Close",
            "next_state": "Closed",
            "allowed": "K9 Unit Commander"
        })
        workflow.append("transitions", {
            "state": "Pending Commander Review",
            "action": "Reject",
            "next_state": "Rejected",
            "allowed": "K9 Unit Commander"
        })
        workflow.append("transitions", {
            "state": "Pending Legal Review",
            "action": "Approve and Close",
            "next_state": "Closed",
            "allowed": "K9 Legal"
        })
        workflow.append("transitions", {
            "state": "Pending Legal Review",
            "action": "Reject",
            "next_state": "Rejected",
            "allowed": "K9 Legal"
        })
        workflow.append("transitions", {
            "state": "Rejected",
            "action": "Resubmit",
            "next_state": "Pending Commander Review",
            "allowed": "K9 Handler"
        })

        workflow.insert()
        frappe.db.commit()
        print("Created K9 Incident Report Workflow")

    # K9 Medical Leave Workflow
    if not frappe.db.exists("Workflow", "K9 Medical Leave Workflow"):
        workflow = frappe.new_doc("Workflow")
        workflow.name = "K9 Medical Leave Workflow"
        workflow.document_type = "K9 Medical Leave"
        workflow.is_active = 1
        workflow.workflow_state_field = "workflow_state"

        # Add states
        workflow.append("states", {
            "state": "Pending",
            "doc_status": 0,
            "allow_edit": "K9 Handler,K9 Veterinarian"
        })
        workflow.append("states", {
            "state": "Approved",
            "doc_status": 1,
            "allow_edit": ""
        })
        workflow.append("states", {
            "state": "Active",
            "doc_status": 1,
            "allow_edit": "K9 Veterinarian"
        })
        workflow.append("states", {
            "state": "Completed",
            "doc_status": 1,
            "allow_edit": ""
        })
        workflow.append("states", {
            "state": "Cancelled",
            "doc_status": 2,
            "allow_edit": ""
        })

        # Add transitions
        workflow.append("transitions", {
            "state": "Pending",
            "action": "Approve",
            "next_state": "Approved",
            "allowed": "K9 Veterinarian,K9 Unit Commander"
        })
        workflow.append("transitions", {
            "state": "Pending",
            "action": "Cancel",
            "next_state": "Cancelled",
            "allowed": "K9 Veterinarian,K9 Unit Commander"
        })
        workflow.append("transitions", {
            "state": "Active",
            "action": "Complete",
            "next_state": "Completed",
            "allowed": "K9 Veterinarian"
        })

        workflow.insert()
        frappe.db.commit()
        print("Created K9 Medical Leave Workflow")

    frappe.destroy()

if __name__ == "__main__":
    create_k9_roles()
    create_k9_workflows()