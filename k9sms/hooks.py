app_name = "k9sms"
app_title = "K9 Management System"
app_publisher = "CoaleTech"
app_description = "Enterprise Resource Planning for K9 Units - Police, Military, Security, Search & Rescue"
app_email = "support@coalescesolutions.com"
app_license = "MIT"

# Branding
# --------
app_logo_url = "/assets/k9sms/images/k9-logo.svg"
app_home = "/desk/k9_operations"

# Apps
# ------------------

required_apps = ["frappe", "erpnext", "hrms"]

# Add to Apps Screen (Desktop)
add_to_apps_screen = [
	{
		"name": "k9sms",
		"logo": "/assets/k9sms/images/k9-logo.svg",
		"title": "K9 Management System",
		"route": "/desk/k9_operations",
		"has_permission": "k9sms.utils.check_app_permission"
	}
]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/k9sms/css/k9sms.css"
# app_include_js = "/assets/k9sms/js/k9sms.js"

# include js, css files in header of web template
# web_include_css = "/assets/k9sms/css/k9sms.css"
# web_include_js = "/assets/k9sms/js/k9sms.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "k9sms/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "k9sms/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "k9sms.utils.jinja_methods",
# 	"filters": "k9sms.utils.jinja_filters"
# }

# Installation
# ------------

before_install = "k9sms.install.before_install"
after_install = "k9sms.install.after_install"
setup_wizard_complete = "k9sms.setup.setup_wizard_complete"

# Uninstallation
# ------------

# before_uninstall = "k9sms.uninstall.before_uninstall"
# after_uninstall = "k9sms.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "k9sms.utils.before_app_install"
# after_app_install = "k9sms.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "k9sms.utils.before_app_uninstall"
# after_app_uninstall = "k9sms.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "k9sms.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events
# Note: Some logic has been moved to controllers for better maintainability

doc_events = {
    "K9 Training Log": {
        "validate": "k9sms.events.training_log.validate_k9_availability"
        # Note: calculate_metrics and update_profile_stats are now in controller
    },
    # K9 Deployment validation handled in controller (more comprehensive checks)
    "K9 Certification": {
        "before_save": "k9sms.events.certification.update_status",
        "on_submit": "k9sms.events.certification.update_profile_status"
    },
    "K9 Feeding Log": {
        "before_insert": "k9sms.events.feeding_log.prefill_from_diet_plan",
        "before_save": "k9sms.events.feeding_log.calculate_variance",
        "on_submit": "k9sms.events.feeding_log.create_stock_entry"
    },
    "K9 Medical Record": {
        "before_save": "k9sms.events.medical_record.calculate_costs",
        "on_submit": "k9sms.events.medical_record.update_profile"
    },
    "K9 Medical Leave": {
        "on_submit": "k9sms.events.medical_leave.update_k9_status"
    },
    "K9 Profile": {
        "before_save": "k9sms.events.k9_profile.calculate_age"
    }
    # K9 Weight Log logic now fully in controller (before_save, on_submit)
}

# Scheduled Tasks
# ---------------

scheduler_events = {
    "daily": [
        "k9sms.tasks.check_certification_expiry",
        "k9sms.tasks.send_vaccination_reminders",
        "k9sms.tasks.check_stock_levels",
        "k9sms.tasks.update_medical_leave_status"
    ],
    "weekly": [
        "k9sms.tasks.analyze_weight_trends"
    ],
    "monthly": [
        "k9sms.tasks.generate_training_compliance_report"
    ]
}
# 	"hourly": [
# 		"k9sms.tasks.hourly"
# 	],
# 	"weekly": [
# 		"k9sms.tasks.weekly"
# 	],
# 	"monthly": [
# 		"k9sms.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "k9sms.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "k9sms.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "k9sms.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "k9sms.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["k9sms.utils.before_request"]
# after_request = ["k9sms.utils.after_request"]

# Job Events
# ----------
# before_job = ["k9sms.utils.before_job"]
# after_job = ["k9sms.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"k9sms.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

# Fixtures
# --------
# Note: K9 Vaccine Type, K9 Specialization, and K9 Breed have their own JSON fixture files
# in the fixtures/ directory and will be imported automatically.

fixtures = [
    {
        "dt": "Role",
        "filters": [
            [
                "name",
                "like",
                "K9%"
            ]
        ]
    },
    {
        "dt": "Workflow"
    },
    {
        "dt": "Workspace",
        "filters": [
            [
                "module",
                "like",
                "K9%"
            ]
        ]
    }
]

