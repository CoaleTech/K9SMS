"""
Create K9SMS Roles Migration Script

This script creates all 9 K9 roles with proper permissions as specified in K9SMS.md.

Run: bench execute k9sms.patches.create_k9_roles.execute
"""

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields


def execute():
	"""Create all K9SMS roles with proper permissions"""

	# Define all 9 K9 roles as specified in K9SMS.md lines 78-218
	roles = [
		{
			"role_name": "K9 System Manager",
			"desk_access": 1,
			"restrict_to_domain": None,
			"disabled": 0,
			"is_custom": 1,
			"two_factor_auth": 0,
			"home_page": None,
			"description": "Full system administration access",
		},
		{
			"role_name": "K9 Unit Commander",
			"desk_access": 1,
			"restrict_to_domain": None,
			"disabled": 0,
			"is_custom": 1,
			"two_factor_auth": 0,
			"home_page": None,
			"description": "Unit leadership with approval authority and dashboard access",
		},
		{
			"role_name": "K9 Training Supervisor",
			"desk_access": 1,
			"restrict_to_domain": None,
			"disabled": 0,
			"is_custom": 1,
			"two_factor_auth": 0,
			"home_page": None,
			"description": "Training program management and certification oversight",
		},
		{
			"role_name": "K9 Veterinarian",
			"desk_access": 1,
			"restrict_to_domain": None,
			"disabled": 0,
			"is_custom": 1,
			"two_factor_auth": 0,
			"home_page": None,
			"description": "Medical records and health management access",
		},
		{
			"role_name": "K9 Quartermaster",
			"desk_access": 1,
			"restrict_to_domain": None,
			"disabled": 0,
			"is_custom": 1,
			"two_factor_auth": 0,
			"home_page": None,
			"description": "Inventory, procurement, and logistics management",
		},
		{
			"role_name": "K9 Handler",
			"desk_access": 1,
			"restrict_to_domain": None,
			"disabled": 0,
			"is_custom": 1,
			"two_factor_auth": 0,
			"home_page": None,
			"description": "Field handler with access to assigned K9s and logging",
		},
		{
			"role_name": "K9 Kennel Technician",
			"desk_access": 1,
			"restrict_to_domain": None,
			"disabled": 0,
			"is_custom": 1,
			"two_factor_auth": 0,
			"home_page": None,
			"description": "Facility management and basic care duties",
		},
		{
			"role_name": "K9 Legal",
			"desk_access": 1,
			"restrict_to_domain": None,
			"disabled": 0,
			"is_custom": 1,
			"two_factor_auth": 0,
			"home_page": None,
			"description": "Legal review access for incidents and court documentation",
		},
		{
			"role_name": "K9 Auditor",
			"desk_access": 1,
			"restrict_to_domain": None,
			"disabled": 0,
			"is_custom": 1,
			"two_factor_auth": 0,
			"home_page": None,
			"description": "Read-only access for compliance audits",
		},
	]

	for role_data in roles:
		role_name = role_data["role_name"]
		description = role_data.pop("description", "")

		# Check if role already exists
		if frappe.db.exists("Role", role_name):
			frappe.msgprint(f"Role {role_name} already exists, skipping...")
			continue

		# Create the role
		role = frappe.get_doc({
			"doctype": "Role",
			"role_name": role_name,
			**role_data
		})
		role.insert()
		frappe.msgprint(f"Created role: {role_name}")

	frappe.msgprint("K9SMS roles created successfully!")


def add_k9_role_permissions():
	"""
	Add role-level permissions to K9SMS doctypes.

	Note: Doctype-level permissions are already configured in each doctype's JSON file.
	This function handles any additional role-level configuration if needed.
	"""
	pass  # Permissions are configured at the doctype level in the JSON files


def get_role_permissions(role_name):
	"""
	Return the permission levels for a given role as specified in K9SMS.md.

	Args:
		role_name (str): Name of the K9 role

	Returns:
		list: List of permission strings (e.g., 'read', 'write', 'create')
	"""
	role_permissions_map = {
		"K9 System Manager": ["read", "write", "create", "delete", "submit", "cancel", "amend", "report", "import", "export", "print", "share"],
		"K9 Unit Commander": ["read", "write", "create", "delete", "submit", "cancel", "report", "export", "print"],
		"K9 Training Supervisor": ["read", "write", "create", "submit", "report", "export", "print"],
		"K9 Veterinarian": ["read", "write", "create", "submit", "report", "export", "print"],
		"K9 Quartermaster": ["read", "write", "create", "submit", "report", "export", "print"],
		"K9 Handler": ["read", "write", "create"],
		"K9 Kennel Technician": ["read", "write", "create"],
		"K9 Legal": ["read", "write", "report", "export", "print"],
		"K9 Auditor": ["read", "report", "export", "print"],
	}

	return role_permissions_map.get(role_name, [])


if __name__ == "__main__":
	execute()
