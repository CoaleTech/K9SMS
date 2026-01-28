{
  "app_info": {
    "app_name": "K9SMS",
    "app_title": "K9 Management System",
    "app_publisher": "CoaleTech",
    "app_description": "Enterprise Resource Planning for K9 Units - Police, Military, Security, Search & Rescue",
    "app_version": "1.0.0",
    "app_license": "MIT",
    "required_apps": [
      "frappe",
      "erpnext",
      "hrms"
    ],
    "frappe_version": ">=16.0.0",
    "erpnext_version": ">=16.0.0",
    "hrms_version": ">=16.0.0",
    "python_version": ">=3.11",
    "node_version": ">=18.0.0",
    "v16_compatibility_notes": {
      "query_builder": "All frappe.get_all/get_list calls use Query Builder backend",
      "default_sort": "List views default to creation field sorting (not modified)",
      "post_requests": "State-changing API methods require POST requests only",
      "map_view": "Map view now uses paginated list rendering (20 items default)",
      "virtual_fields": "Virtual fields excluded from get_valid_columns()",
      "role_assignment": "Multi-role assignment supported natively without Role Profiles"
    }
  },
  "modules": [
    {
      "module_name": "K9 Management",
      "category": "Modules",
      "icon": "shield",
      "color": "#1E3A5F",
      "label": "K9 Management",
      "description": "Core K9 profile and handler management",
      "v16_workspace_config": {
        "type": "module",
        "public": true,
        "app": "k9_management",
        "icon": "shield",
        "is_hidden": false
      }
    },
    {
      "module_name": "K9 Health",
      "category": "Modules",
      "icon": "heart",
      "color": "#2E7D32",
      "label": "K9 Health",
      "description": "Medical records, vaccinations, and health tracking"
    },
    {
      "module_name": "K9 Training",
      "category": "Modules",
      "icon": "graduation-cap",
      "color": "#F57C00",
      "label": "K9 Training",
      "description": "Training logs, certifications, and skill management"
    },
    {
      "module_name": "K9 Operations",
      "category": "Modules",
      "icon": "map-pin",
      "color": "#C62828",
      "label": "K9 Operations",
      "description": "Deployments, incidents, and operational tracking"
    },
    {
      "module_name": "K9 Logistics",
      "category": "Modules",
      "icon": "package",
      "color": "#6A1B9A",
      "label": "K9 Logistics",
      "description": "Feeding, inventory, and vehicle management"
    }
  ],
  "roles": [
    {
      "role_name": "K9 System Manager",
      "desk_access": true,
      "description": "Full system administration access",
      "permissions": [
        "read",
        "write",
        "create",
        "delete",
        "submit",
        "cancel",
        "amend",
        "report",
        "import",
        "export",
        "print",
        "share"
      ],
      "v16_features": {
        "can_clone_roles": true,
        "data_masking_exempt": true
      }
    },
    {
      "role_name": "K9 Unit Commander",
      "desk_access": true,
      "description": "Unit leadership with approval authority and dashboard access",
      "permissions": [
        "read",
        "write",
        "create",
        "delete",
        "submit",
        "cancel",
        "report",
        "export",
        "print"
      ],
      "v16_features": {
        "sidebar_workspace": "K9 Commander Dashboard",
        "restrict_to_domain": false
      }
    },
    {
      "role_name": "K9 Training Supervisor",
      "desk_access": true,
      "description": "Training program management and certification oversight",
      "permissions": [
        "read",
        "write",
        "create",
        "submit",
        "report",
        "export",
        "print"
      ]
    },
    {
      "role_name": "K9 Veterinarian",
      "desk_access": true,
      "description": "Medical records and health management access",
      "permissions": [
        "read",
        "write",
        "create",
        "submit",
        "report",
        "export",
        "print"
      ],
      "v16_features": {
        "data_masking_fields": [
          "microchip_id",
          "medical_notes"
        ]
      }
    },
    {
      "role_name": "K9 Quartermaster",
      "desk_access": true,
      "description": "Inventory, procurement, and logistics management",
      "permissions": [
        "read",
        "write",
        "create",
        "submit",
        "report",
        "export",
        "print"
      ]
    },
    {
      "role_name": "K9 Handler",
      "desk_access": true,
      "description": "Field handler with access to assigned K9s and logging",
      "permissions": [
        "read",
        "write",
        "create"
      ],
      "v16_features": {
        "primary_workspace": "K9 Handler App",
        "mobile_optimized": true
      }
    },
    {
      "role_name": "K9 Kennel Technician",
      "desk_access": true,
      "description": "Facility management and basic care duties",
      "permissions": [
        "read",
        "write",
        "create"
      ]
    },
    {
      "role_name": "K9 Legal",
      "desk_access": true,
      "description": "Legal review access for incidents and court documentation",
      "permissions": [
        "read",
        "write",
        "report",
        "export",
        "print"
      ]
    },
    {
      "role_name": "K9 Auditor",
      "desk_access": true,
      "description": "Read-only access for compliance audits",
      "permissions": [
        "read",
        "report",
        "export",
        "print"
      ],
      "v16_features": {
        "restrict_user_permissions": true
      }
    }
  ],
  "workspaces": {
    "v16_workspace_features": {
      "persistent_sidebar": true,
      "collapsible": true,
      "app_switcher": true,
      "private_workspaces": true,
      "links_support": [
        "doctype",
        "page",
        "report",
        "external_url"
      ]
    },
    "workspaces": [
      {
        "name": "K9 Management",
        "module": "K9 Management",
        "label": "K9 Management",
        "icon": "shield",
        "is_public": true,
        "shortcuts": [
          {
            "type": "doctype",
            "link_to": "K9 Profile",
            "label": "K9 Profiles"
          },
          {
            "type": "doctype",
            "link_to": "K9 Handler Assignment",
            "label": "Assignments"
          },
          {
            "type": "report",
            "link_to": "K9 Unit Readiness",
            "label": "Unit Readiness"
          }
        ],
        "links": [
          {
            "type": "Card",
            "label": "Master Data",
            "items": [
              {
                "type": "doctype",
                "name": "K9 Profile"
              },
              {
                "type": "doctype",
                "name": "K9 Breed"
              },
              {
                "type": "doctype",
                "name": "K9 Kennel Facility"
              },
              {
                "type": "doctype",
                "name": "K9 Handler Assignment"
              }
            ]
          },
          {
            "type": "Card",
            "label": "Reports & Analytics",
            "items": [
              {
                "type": "report",
                "name": "K9 Unit Readiness",
                "is_query_report": true
              },
              {
                "type": "report",
                "name": "K9 Service Statistics",
                "is_query_report": true
              }
            ]
          }
        ],
        "charts": [
          {
            "chart_name": "K9 Status Distribution",
            "chart_type": "Count",
            "document_type": "K9 Profile",
            "group_by_type": "Count",
            "group_by_based_on": "status",
            "filters_json": "{\"status\": [\"not in\", [\"Deceased\", \"Transferred\"]]}",
            "type": "Donut"
          }
        ],
        "number_cards": [
          {
            "name": "Active K9s",
            "document_type": "K9 Profile",
            "filters_json": "{\"status\": \"Active\"}",
            "function": "Count"
          },
          {
            "name": "On Medical Leave",
            "document_type": "K9 Profile",
            "filters_json": "{\"status\": \"Medical Leave\"}",
            "function": "Count"
          }
        ]
      },
      {
        "name": "K9 Health",
        "module": "K9 Health",
        "label": "K9 Health",
        "icon": "heart",
        "is_public": true,
        "shortcuts": [
          {
            "type": "doctype",
            "link_to": "K9 Medical Record",
            "label": "Medical Records"
          },
          {
            "type": "doctype",
            "link_to": "K9 Weight Log",
            "label": "Weight Logs"
          },
          {
            "type": "report",
            "link_to": "K9 Health Summary",
            "label": "Health Summary"
          }
        ],
        "links": [
          {
            "type": "Card",
            "label": "Medical Management",
            "items": [
              {
                "type": "doctype",
                "name": "K9 Medical Record"
              },
              {
                "type": "doctype",
                "name": "K9 Weight Log"
              },
              {
                "type": "doctype",
                "name": "K9 Medical Leave"
              },
              {
                "type": "doctype",
                "name": "Veterinary Provider"
              }
            ]
          },
          {
            "type": "Card",
            "label": "Configuration",
            "items": [
              {
                "type": "doctype",
                "name": "K9 Vaccine Type"
              }
            ]
          }
        ]
      },
      {
        "name": "K9 Training",
        "module": "K9 Training",
        "label": "K9 Training",
        "icon": "graduation-cap",
        "is_public": true,
        "shortcuts": [
          {
            "type": "doctype",
            "link_to": "K9 Training Log",
            "label": "Training Logs"
          },
          {
            "type": "doctype",
            "link_to": "K9 Certification",
            "label": "Certifications"
          },
          {
            "type": "report",
            "link_to": "K9 Training Compliance Report",
            "label": "Compliance Report"
          }
        ],
        "links": [
          {
            "type": "Card",
            "label": "Training Records",
            "items": [
              {
                "type": "doctype",
                "name": "K9 Training Log"
              },
              {
                "type": "doctype",
                "name": "K9 Certification"
              }
            ]
          },
          {
            "type": "Card",
            "label": "Configuration",
            "items": [
              {
                "type": "doctype",
                "name": "K9 Specialization"
              }
            ]
          }
        ]
      },
      {
        "name": "K9 Operations",
        "module": "K9 Operations",
        "label": "K9 Operations",
        "icon": "map-pin",
        "is_public": true,
        "shortcuts": [
          {
            "type": "doctype",
            "link_to": "K9 Deployment",
            "label": "Deployments"
          },
          {
            "type": "doctype",
            "link_to": "K9 Incident Report",
            "label": "Incidents"
          },
          {
            "type": "report",
            "link_to": "K9 Deployment Statistics",
            "label": "Statistics"
          }
        ]
      },
      {
        "name": "K9 Logistics",
        "module": "K9 Logistics",
        "label": "K9 Logistics",
        "icon": "package",
        "is_public": true,
        "shortcuts": [
          {
            "type": "doctype",
            "link_to": "K9 Feeding Log",
            "label": "Feeding Logs"
          },
          {
            "type": "doctype",
            "link_to": "K9 Diet Plan",
            "label": "Diet Plans"
          },
          {
            "type": "doctype",
            "link_to": "K9 Vehicle",
            "label": "Vehicles"
          }
        ]
      },
      {
        "name": "K9 Handler App",
        "module": "K9 Management",
        "label": "Handler Dashboard",
        "icon": "user",
        "is_public": false,
        "for_user": true,
        "restrict_to_role": "K9 Handler",
        "v16_config": {
          "is_private": true,
          "mobile_optimized": true
        }
      }
    ]
  },
  "doctypes": {
    "v16_doctype_features": {
      "notes": [
        "Default list sorting changed to 'creation' field instead of 'modified'",
        "Field-level data masking available for sensitive fields",
        "UUID naming rule available: 'UUID' option in naming_rule",
        "Virtual fields excluded from get_valid_columns() automatically",
        "Child tables support multi-row duplication",
        "Horizontal scrolling enabled for wide child tables",
        "Sidebars positioned on right side of forms",
        "Form tabs accessible via URL hash (#tab_name)"
      ],
      "form_improvements": {
        "sidebar_position": "right",
        "full_width_default": true,
        "tab_url_support": true,
        "improved_spacing": true
      },
      "list_view_improvements": {
        "default_sort": "creation desc",
        "pagination_improved": true,
        "filter_builder": true,
        "map_view_paginated": true
      }
    },
    "master_data": [
      {
        "name": "K9 Breed",
        "module": "K9 Management",
        "naming_rule": "By fieldname",
        "autoname": "field:breed_name",
        "is_submittable": false,
        "track_changes": true,
        "sort_field": "creation",
        "sort_order": "desc",
        "fields": [
          {
            "fieldname": "breed_name",
            "label": "Breed Name",
            "fieldtype": "Data",
            "reqd": 1,
            "unique": 1,
            "in_list_view": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "breed_group",
            "label": "Breed Group",
            "fieldtype": "Select",
            "options": "Herding\nWorking\nSporting\nHound\nTerrier\nToy\nNon-Sporting\nMixed",
            "in_list_view": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "column_break_1",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "average_lifespan_years",
            "label": "Avg Lifespan (Years)",
            "fieldtype": "Int",
            "default": "10"
          },
          {
            "fieldname": "typical_service_years",
            "label": "Typical Service Years",
            "fieldtype": "Int",
            "default": "8"
          },
          {
            "fieldname": "section_physical",
            "label": "Physical Characteristics",
            "fieldtype": "Section Break"
          },
          {
            "fieldname": "average_weight_male_kg",
            "label": "Avg Weight Male (kg)",
            "fieldtype": "Float",
            "precision": 1
          },
          {
            "fieldname": "average_weight_female_kg",
            "label": "Avg Weight Female (kg)",
            "fieldtype": "Float",
            "precision": 1
          },
          {
            "fieldname": "column_break_2",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "average_height_male_cm",
            "label": "Avg Height Male (cm)",
            "fieldtype": "Float",
            "precision": 1
          },
          {
            "fieldname": "average_height_female_cm",
            "label": "Avg Height Female (cm)",
            "fieldtype": "Float",
            "precision": 1
          },
          {
            "fieldname": "section_health",
            "label": "Health Considerations",
            "fieldtype": "Section Break",
            "collapsible": 1
          },
          {
            "fieldname": "common_health_issues",
            "label": "Common Health Issues",
            "fieldtype": "Small Text"
          },
          {
            "fieldname": "recommended_tests",
            "label": "Recommended Health Tests",
            "fieldtype": "Small Text"
          },
          {
            "fieldname": "section_working",
            "label": "Working Characteristics",
            "fieldtype": "Section Break",
            "collapsible": 1
          },
          {
            "fieldname": "suitable_specializations",
            "label": "Suitable Specializations",
            "fieldtype": "Table MultiSelect",
            "options": "K9 Specialization Item"
          },
          {
            "fieldname": "breed_notes",
            "label": "Notes",
            "fieldtype": "Text Editor"
          }
        ],
        "permissions": [
          {
            "role": "K9 System Manager",
            "read": 1,
            "write": 1,
            "create": 1,
            "delete": 1
          },
          {
            "role": "K9 Unit Commander",
            "read": 1,
            "write": 1,
            "create": 1
          },
          {
            "role": "K9 Veterinarian",
            "read": 1
          },
          {
            "role": "K9 Handler",
            "read": 1
          }
        ]
      },
      {
        "name": "K9 Specialization",
        "module": "K9 Training",
        "naming_rule": "By fieldname",
        "autoname": "field:specialization_name",
        "is_submittable": false,
        "track_changes": true,
        "sort_field": "creation",
        "sort_order": "desc",
        "fields": [
          {
            "fieldname": "specialization_name",
            "label": "Specialization Name",
            "fieldtype": "Data",
            "reqd": 1,
            "unique": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "specialization_code",
            "label": "Code",
            "fieldtype": "Data",
            "reqd": 1,
            "unique": 1
          },
          {
            "fieldname": "category",
            "label": "Category",
            "fieldtype": "Select",
            "options": "Detection\nPatrol\nTracking\nSearch & Rescue\nProtection\nOther",
            "reqd": 1,
            "in_list_view": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "column_break_1",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "certifying_body",
            "label": "Certifying Body",
            "fieldtype": "Data"
          },
          {
            "fieldname": "certification_validity_months",
            "label": "Validity (Months)",
            "fieldtype": "Int",
            "default": "12"
          },
          {
            "fieldname": "section_requirements",
            "label": "Training Requirements",
            "fieldtype": "Section Break"
          },
          {
            "fieldname": "initial_training_hours",
            "label": "Initial Training Hours",
            "fieldtype": "Int"
          },
          {
            "fieldname": "monthly_maintenance_hours",
            "label": "Monthly Maintenance Hours",
            "fieldtype": "Int"
          },
          {
            "fieldname": "column_break_2",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "minimum_proficiency_score",
            "label": "Min Proficiency Score (%)",
            "fieldtype": "Percent",
            "default": "80"
          },
          {
            "fieldname": "recertification_requirements",
            "label": "Recertification Requirements",
            "fieldtype": "Small Text"
          },
          {
            "fieldname": "section_aids",
            "label": "Training Aids",
            "fieldtype": "Section Break",
            "collapsible": 1
          },
          {
            "fieldname": "training_aids",
            "label": "Standard Training Aids",
            "fieldtype": "Table",
            "options": "K9 Training Aid Item"
          },
          {
            "fieldname": "description",
            "label": "Description",
            "fieldtype": "Text Editor"
          }
        ],
        "permissions": [
          {
            "role": "K9 System Manager",
            "read": 1,
            "write": 1,
            "create": 1,
            "delete": 1
          },
          {
            "role": "K9 Unit Commander",
            "read": 1,
            "write": 1,
            "create": 1
          },
          {
            "role": "K9 Training Supervisor",
            "read": 1,
            "write": 1,
            "create": 1
          },
          {
            "role": "K9 Handler",
            "read": 1
          }
        ]
      },
      {
        "name": "K9 Kennel Facility",
        "module": "K9 Management",
        "naming_rule": "By fieldname",
        "autoname": "field:facility_name",
        "is_submittable": false,
        "track_changes": true,
        "sort_field": "creation",
        "sort_order": "desc",
        "show_title_field_in_link": true,
        "title_field": "facility_name",
        "fields": [
          {
            "fieldname": "facility_name",
            "label": "Facility Name",
            "fieldtype": "Data",
            "reqd": 1,
            "unique": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "facility_type",
            "label": "Facility Type",
            "fieldtype": "Select",
            "options": "Primary Kennel\nField Kennel\nVeterinary Facility\nTraining Center\nTemporary Housing",
            "reqd": 1,
            "in_list_view": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "capacity",
            "label": "K9 Capacity",
            "fieldtype": "Int",
            "reqd": 1
          },
          {
            "fieldname": "column_break_1",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "status",
            "label": "Status",
            "fieldtype": "Select",
            "options": "Active\nInactive\nUnder Maintenance",
            "default": "Active",
            "in_list_view": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "warehouse",
            "label": "Linked Warehouse",
            "fieldtype": "Link",
            "options": "Warehouse",
            "description": "ERPNext warehouse for inventory tracking"
          },
          {
            "fieldname": "section_location",
            "label": "Location",
            "fieldtype": "Section Break"
          },
          {
            "fieldname": "address",
            "label": "Address",
            "fieldtype": "Small Text"
          },
          {
            "fieldname": "geolocation",
            "label": "GPS Location",
            "fieldtype": "Geolocation"
          },
          {
            "fieldname": "section_contact",
            "label": "Contact Information",
            "fieldtype": "Section Break"
          },
          {
            "fieldname": "contact_person",
            "label": "Contact Person",
            "fieldtype": "Link",
            "options": "User"
          },
          {
            "fieldname": "contact_phone",
            "label": "Contact Phone",
            "fieldtype": "Data",
            "options": "Phone"
          }
        ],
        "permissions": [
          {
            "role": "K9 System Manager",
            "read": 1,
            "write": 1,
            "create": 1,
            "delete": 1
          },
          {
            "role": "K9 Unit Commander",
            "read": 1,
            "write": 1,
            "create": 1
          },
          {
            "role": "K9 Quartermaster",
            "read": 1,
            "write": 1
          },
          {
            "role": "K9 Handler",
            "read": 1
          }
        ]
      },
      {
        "name": "Veterinary Provider",
        "module": "K9 Health",
        "naming_rule": "By fieldname",
        "autoname": "field:provider_name",
        "is_submittable": false,
        "track_changes": true,
        "sort_field": "creation",
        "sort_order": "desc",
        "fields": [
          {
            "fieldname": "provider_name",
            "label": "Provider Name",
            "fieldtype": "Data",
            "reqd": 1,
            "unique": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "provider_type",
            "label": "Provider Type",
            "fieldtype": "Select",
            "options": "Veterinary Clinic\nAnimal Hospital\nEmergency Vet\nMobile Vet\nSpecialist",
            "reqd": 1,
            "in_list_view": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "license_number",
            "label": "License Number",
            "fieldtype": "Data"
          },
          {
            "fieldname": "column_break_1",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "is_approved",
            "label": "Approved Provider",
            "fieldtype": "Check",
            "default": 1
          },
          {
            "fieldname": "is_emergency",
            "label": "24/7 Emergency Services",
            "fieldtype": "Check"
          },
          {
            "fieldname": "section_contact",
            "label": "Contact Information",
            "fieldtype": "Section Break"
          },
          {
            "fieldname": "address",
            "label": "Address",
            "fieldtype": "Small Text"
          },
          {
            "fieldname": "phone",
            "label": "Phone",
            "fieldtype": "Data",
            "options": "Phone"
          },
          {
            "fieldname": "emergency_phone",
            "label": "Emergency Phone",
            "fieldtype": "Data",
            "options": "Phone"
          },
          {
            "fieldname": "column_break_2",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "email",
            "label": "Email",
            "fieldtype": "Data",
            "options": "Email"
          },
          {
            "fieldname": "geolocation",
            "label": "GPS Location",
            "fieldtype": "Geolocation"
          },
          {
            "fieldname": "section_services",
            "label": "Services",
            "fieldtype": "Section Break",
            "collapsible": 1
          },
          {
            "fieldname": "specialties",
            "label": "Specialties",
            "fieldtype": "Small Text"
          },
          {
            "fieldname": "notes",
            "label": "Notes",
            "fieldtype": "Text Editor"
          }
        ],
        "permissions": [
          {
            "role": "K9 System Manager",
            "read": 1,
            "write": 1,
            "create": 1,
            "delete": 1
          },
          {
            "role": "K9 Unit Commander",
            "read": 1,
            "write": 1,
            "create": 1
          },
          {
            "role": "K9 Veterinarian",
            "read": 1,
            "write": 1,
            "create": 1
          },
          {
            "role": "K9 Handler",
            "read": 1
          }
        ]
      },
      {
        "name": "K9 Vaccine Type",
        "module": "K9 Health",
        "naming_rule": "By fieldname",
        "autoname": "field:vaccine_name",
        "is_submittable": false,
        "track_changes": true,
        "sort_field": "creation",
        "sort_order": "desc",
        "fields": [
          {
            "fieldname": "vaccine_name",
            "label": "Vaccine Name",
            "fieldtype": "Data",
            "reqd": 1,
            "unique": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "vaccine_code",
            "label": "Code",
            "fieldtype": "Data",
            "reqd": 1
          },
          {
            "fieldname": "category",
            "label": "Category",
            "fieldtype": "Select",
            "options": "Core\nNon-Core\nRequired by Law",
            "reqd": 1,
            "in_list_view": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "column_break_1",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "validity_months",
            "label": "Validity (Months)",
            "fieldtype": "Int",
            "reqd": 1,
            "default": "12"
          },
          {
            "fieldname": "reminder_days_before",
            "label": "Reminder Days Before",
            "fieldtype": "Int",
            "default": "30"
          },
          {
            "fieldname": "description",
            "label": "Description",
            "fieldtype": "Text Editor"
          }
        ],
        "permissions": [
          {
            "role": "K9 System Manager",
            "read": 1,
            "write": 1,
            "create": 1,
            "delete": 1
          },
          {
            "role": "K9 Veterinarian",
            "read": 1,
            "write": 1,
            "create": 1
          },
          {
            "role": "K9 Handler",
            "read": 1
          }
        ]
      }
    ],
    "core": [
      {
        "name": "K9 Profile",
        "module": "K9 Management",
        "naming_rule": "Expression",
        "autoname": "naming_series:",
        "naming_series": "K9-.YYYY.-.#####",
        "is_submittable": false,
        "track_changes": true,
        "image_field": "k9_photo",
        "show_title_field_in_link": true,
        "title_field": "call_name",
        "search_fields": "k9_name, call_name, microchip_id",
        "sort_field": "creation",
        "sort_order": "desc",
        "v16_form_config": {
          "sidebar_position": "right",
          "enable_tab_urls": true,
          "tabs": [
            "identity",
            "lifecycle",
            "assignment",
            "health",
            "training",
            "documents",
            "statistics"
          ]
        },
        "v16_data_masking": {
          "enabled": true,
          "masked_fields": [
            "microchip_id"
          ],
          "exempt_roles": [
            "K9 System Manager",
            "K9 Unit Commander",
            "K9 Veterinarian"
          ]
        },
        "fields": [
          {
            "fieldname": "tab_identity",
            "label": "Identity",
            "fieldtype": "Tab Break"
          },
          {
            "fieldname": "k9_photo",
            "label": "Photo",
            "fieldtype": "Attach Image"
          },
          {
            "fieldname": "k9_name",
            "label": "Registered Name",
            "fieldtype": "Data",
            "reqd": 1,
            "in_list_view": 1,
            "in_standard_filter": 1,
            "bold": 1
          },
          {
            "fieldname": "call_name",
            "label": "Call Name",
            "fieldtype": "Data",
            "reqd": 1,
            "in_list_view": 1,
            "bold": 1
          },
          {
            "fieldname": "column_break_identity",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "breed",
            "label": "Breed",
            "fieldtype": "Link",
            "options": "K9 Breed",
            "reqd": 1,
            "in_list_view": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "sex",
            "label": "Sex",
            "fieldtype": "Select",
            "options": "Male\nFemale\nNeutered Male\nSpayed Female",
            "reqd": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "color_markings",
            "label": "Color & Markings",
            "fieldtype": "Small Text"
          },
          {
            "fieldname": "section_identification",
            "label": "Identification",
            "fieldtype": "Section Break"
          },
          {
            "fieldname": "microchip_id",
            "label": "Microchip ID",
            "fieldtype": "Data",
            "reqd": 1,
            "unique": 1,
            "description": "15-digit ISO microchip number"
          },
          {
            "fieldname": "tattoo_brand",
            "label": "Tattoo/Brand ID",
            "fieldtype": "Data"
          },
          {
            "fieldname": "column_break_id",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "registration_number",
            "label": "Registration Number",
            "fieldtype": "Data",
            "description": "AKC/UKC/Agency registration"
          },
          {
            "fieldname": "badge_number",
            "label": "Badge/Service Number",
            "fieldtype": "Data"
          },
          {
            "fieldname": "tab_lifecycle",
            "label": "Lifecycle",
            "fieldtype": "Tab Break"
          },
          {
            "fieldname": "date_of_birth",
            "label": "Date of Birth",
            "fieldtype": "Date",
            "reqd": 1
          },
          {
            "fieldname": "current_age",
            "label": "Current Age",
            "fieldtype": "Data",
            "read_only": 1,
            "description": "Calculated automatically"
          },
          {
            "fieldname": "date_acquired",
            "label": "Date Acquired",
            "fieldtype": "Date",
            "reqd": 1
          },
          {
            "fieldname": "column_break_lifecycle",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "acquisition_source",
            "label": "Acquisition Source",
            "fieldtype": "Data",
            "description": "Breeder, donor, transfer source"
          },
          {
            "fieldname": "acquisition_cost",
            "label": "Acquisition Cost",
            "fieldtype": "Currency"
          },
          {
            "fieldname": "section_status",
            "label": "Current Status",
            "fieldtype": "Section Break"
          },
          {
            "fieldname": "status",
            "label": "Status",
            "fieldtype": "Select",
            "options": "Active\nIn Training\nMedical Leave\nLight Duty\nRetired\nDeceased\nTransferred",
            "default": "Active",
            "reqd": 1,
            "in_list_view": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "status_reason",
            "label": "Status Reason",
            "fieldtype": "Small Text",
            "depends_on": "eval:['Medical Leave', 'Light Duty', 'Retired', 'Deceased', 'Transferred'].includes(doc.status)"
          },
          {
            "fieldname": "column_break_status",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "status_changed_on",
            "label": "Status Changed On",
            "fieldtype": "Date",
            "read_only": 1
          },
          {
            "fieldname": "status_changed_by",
            "label": "Status Changed By",
            "fieldtype": "Link",
            "options": "User",
            "read_only": 1
          },
          {
            "fieldname": "section_retirement",
            "label": "Retirement Planning",
            "fieldtype": "Section Break",
            "collapsible": 1
          },
          {
            "fieldname": "projected_retirement_date",
            "label": "Projected Retirement Date",
            "fieldtype": "Date"
          },
          {
            "fieldname": "actual_retirement_date",
            "label": "Actual Retirement Date",
            "fieldtype": "Date",
            "depends_on": "eval:doc.status == 'Retired'"
          },
          {
            "fieldname": "retirement_reason",
            "label": "Retirement Reason",
            "fieldtype": "Select",
            "options": "\nAge\nHealth\nPerformance\nHandler Retirement\nOther",
            "depends_on": "eval:doc.status == 'Retired'"
          },
          {
            "fieldname": "column_break_retire",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "adoption_status",
            "label": "Adoption Status",
            "fieldtype": "Select",
            "options": "\nWith Handler\nWith Family\nWith Organization\nDeceased",
            "depends_on": "eval:doc.status == 'Retired'"
          },
          {
            "fieldname": "adopter_info",
            "label": "Adopter Information",
            "fieldtype": "Small Text",
            "depends_on": "eval:doc.status == 'Retired'"
          },
          {
            "fieldname": "tab_assignment",
            "label": "Assignment",
            "fieldtype": "Tab Break"
          },
          {
            "fieldname": "current_handler",
            "label": "Primary Handler",
            "fieldtype": "Link",
            "options": "Employee",
            "in_list_view": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "backup_handler",
            "label": "Backup Handler",
            "fieldtype": "Link",
            "options": "Employee"
          },
          {
            "fieldname": "column_break_assignment",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "department",
            "label": "Unit/Department",
            "fieldtype": "Link",
            "options": "Department",
            "reqd": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "home_kennel",
            "label": "Home Kennel",
            "fieldtype": "Link",
            "options": "K9 Kennel Facility"
          },
          {
            "fieldname": "assigned_vehicle",
            "label": "Assigned Vehicle",
            "fieldtype": "Link",
            "options": "K9 Vehicle"
          },
          {
            "fieldname": "section_specializations",
            "label": "Specializations",
            "fieldtype": "Section Break"
          },
          {
            "fieldname": "primary_specialization",
            "label": "Primary Specialization",
            "fieldtype": "Link",
            "options": "K9 Specialization",
            "in_standard_filter": 1
          },
          {
            "fieldname": "certification_status",
            "label": "Certification Status",
            "fieldtype": "Select",
            "options": "Valid\nExpiring Soon\nExpired\nNone",
            "read_only": 1
          },
          {
            "fieldname": "specializations",
            "label": "All Specializations",
            "fieldtype": "Table",
            "options": "K9 Profile Specialization"
          },
          {
            "fieldname": "tab_health",
            "label": "Health",
            "fieldtype": "Tab Break"
          },
          {
            "fieldname": "current_weight_kg",
            "label": "Current Weight (kg)",
            "fieldtype": "Float",
            "precision": 2,
            "read_only": 1,
            "description": "Updated from latest weight log"
          },
          {
            "fieldname": "ideal_weight_kg",
            "label": "Ideal Weight (kg)",
            "fieldtype": "Float",
            "precision": 2
          },
          {
            "fieldname": "weight_status",
            "label": "Weight Status",
            "fieldtype": "Select",
            "options": "Normal\nUnderweight\nOverweight\nAlert",
            "read_only": 1
          },
          {
            "fieldname": "column_break_physical",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "height_at_withers_cm",
            "label": "Height at Withers (cm)",
            "fieldtype": "Float",
            "precision": 1
          },
          {
            "fieldname": "temperament_score",
            "label": "Temperament Score",
            "fieldtype": "Rating"
          },
          {
            "fieldname": "temperament_notes",
            "label": "Temperament Notes",
            "fieldtype": "Small Text"
          },
          {
            "fieldname": "section_health_summary",
            "label": "Health Summary",
            "fieldtype": "Section Break"
          },
          {
            "fieldname": "health_status",
            "label": "Health Status",
            "fieldtype": "Select",
            "options": "Healthy\nMonitoring\nTreatment\nCritical",
            "default": "Healthy",
            "read_only": 1
          },
          {
            "fieldname": "health_alert_level",
            "label": "Health Alert Level",
            "fieldtype": "Select",
            "options": "None\nLow\nMedium\nHigh",
            "default": "None",
            "read_only": 1
          },
          {
            "fieldname": "last_vet_visit",
            "label": "Last Vet Visit",
            "fieldtype": "Date",
            "read_only": 1
          },
          {
            "fieldname": "column_break_health",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "next_vaccination_due",
            "label": "Next Vaccination Due",
            "fieldtype": "Date",
            "read_only": 1
          },
          {
            "fieldname": "dietary_restrictions",
            "label": "Dietary Restrictions/Allergies",
            "fieldtype": "Small Text"
          },
          {
            "fieldname": "medical_notes",
            "label": "Medical Notes",
            "fieldtype": "Small Text"
          },
          {
            "fieldname": "tab_training",
            "label": "Training",
            "fieldtype": "Tab Break"
          },
          {
            "fieldname": "html_training_summary",
            "label": "Training Summary",
            "fieldtype": "HTML",
            "options": "<div id='training-summary-chart'></div>"
          },
          {
            "fieldname": "total_training_hours",
            "label": "Total Training Hours",
            "fieldtype": "Float",
            "read_only": 1
          },
          {
            "fieldname": "training_hours_this_month",
            "label": "Training Hours (This Month)",
            "fieldtype": "Float",
            "read_only": 1
          },
          {
            "fieldname": "tab_documents",
            "label": "Documents",
            "fieldtype": "Tab Break"
          },
          {
            "fieldname": "pedigree_papers",
            "label": "Pedigree Papers",
            "fieldtype": "Attach"
          },
          {
            "fieldname": "dna_profile",
            "label": "DNA Profile",
            "fieldtype": "Attach"
          },
          {
            "fieldname": "column_break_bio",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "paw_prints",
            "label": "Paw Prints",
            "fieldtype": "Attach"
          },
          {
            "fieldname": "additional_photos",
            "label": "Additional Photos",
            "fieldtype": "Attach"
          },
          {
            "fieldname": "section_qr",
            "label": "Quick Access",
            "fieldtype": "Section Break"
          },
          {
            "fieldname": "qr_code",
            "label": "Emergency QR Code",
            "fieldtype": "Attach Image",
            "read_only": 1,
            "description": "Scan for emergency medical info"
          },
          {
            "fieldname": "emergency_card_url",
            "label": "Emergency Card URL",
            "fieldtype": "Data",
            "read_only": 1
          },
          {
            "fieldname": "tab_statistics",
            "label": "Statistics",
            "fieldtype": "Tab Break"
          },
          {
            "fieldname": "total_service_days",
            "label": "Total Service Days",
            "fieldtype": "Int",
            "read_only": 1
          },
          {
            "fieldname": "total_deployments",
            "label": "Total Deployments",
            "fieldtype": "Int",
            "read_only": 1
          },
          {
            "fieldname": "column_break_stats",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "total_positive_alerts",
            "label": "Total Positive Alerts",
            "fieldtype": "Int",
            "read_only": 1
          },
          {
            "fieldname": "total_apprehensions",
            "label": "Total Apprehensions",
            "fieldtype": "Int",
            "read_only": 1
          },
          {
            "fieldname": "success_rate",
            "label": "Career Success Rate (%)",
            "fieldtype": "Percent",
            "read_only": 1
          }
        ],
        "permissions": [
          {
            "role": "K9 System Manager",
            "read": 1,
            "write": 1,
            "create": 1,
            "delete": 1,
            "export": 1,
            "import": 1,
            "report": 1,
            "share": 1
          },
          {
            "role": "K9 Unit Commander",
            "read": 1,
            "write": 1,
            "create": 1,
            "delete": 1,
            "export": 1,
            "report": 1
          },
          {
            "role": "K9 Training Supervisor",
            "read": 1,
            "write": 1,
            "report": 1
          },
          {
            "role": "K9 Veterinarian",
            "read": 1,
            "write": 1,
            "report": 1
          },
          {
            "role": "K9 Quartermaster",
            "read": 1,
            "report": 1
          },
          {
            "role": "K9 Handler",
            "read": 1,
            "if_owner": 0
          }
        ],
        "links": [
          {
            "group": "Training",
            "link_doctype": "K9 Training Log",
            "link_fieldname": "k9_profile"
          },
          {
            "group": "Training",
            "link_doctype": "K9 Certification",
            "link_fieldname": "k9_profile"
          },
          {
            "group": "Health",
            "link_doctype": "K9 Medical Record",
            "link_fieldname": "k9_profile"
          },
          {
            "group": "Health",
            "link_doctype": "K9 Weight Log",
            "link_fieldname": "k9_profile"
          },
          {
            "group": "Operations",
            "link_doctype": "K9 Deployment",
            "link_fieldname": "k9_profile"
          },
          {
            "group": "Operations",
            "link_doctype": "K9 Incident Report",
            "link_fieldname": "k9_profile"
          },
          {
            "group": "Logistics",
            "link_doctype": "K9 Feeding Log",
            "link_fieldname": "k9_profile"
          },
          {
            "group": "Logistics",
            "link_doctype": "K9 Diet Plan",
            "link_fieldname": "k9_profile"
          }
        ]
      },
      {
        "name": "K9 Handler Assignment",
        "module": "K9 Management",
        "naming_rule": "Expression",
        "autoname": "naming_series:",
        "naming_series": "ASSIGN-.YYYY.-.#####",
        "is_submittable": true,
        "track_changes": true,
        "sort_field": "creation",
        "sort_order": "desc",
        "fields": [
          {
            "fieldname": "k9_profile",
            "label": "K9 Profile",
            "fieldtype": "Link",
            "options": "K9 Profile",
            "reqd": 1,
            "in_list_view": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "handler",
            "label": "Handler",
            "fieldtype": "Link",
            "options": "Employee",
            "reqd": 1,
            "in_list_view": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "assignment_type",
            "label": "Assignment Type",
            "fieldtype": "Select",
            "options": "Primary\nBackup\nTemporary\nTraining",
            "reqd": 1,
            "in_list_view": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "column_break_1",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "from_date",
            "label": "From Date",
            "fieldtype": "Date",
            "reqd": 1,
            "default": "Today",
            "in_list_view": 1
          },
          {
            "fieldname": "to_date",
            "label": "To Date",
            "fieldtype": "Date",
            "description": "Leave blank for ongoing assignment"
          },
          {
            "fieldname": "is_active",
            "label": "Is Active",
            "fieldtype": "Check",
            "default": 1,
            "read_only": 1
          },
          {
            "fieldname": "section_details",
            "label": "Assignment Details",
            "fieldtype": "Section Break"
          },
          {
            "fieldname": "reason",
            "label": "Reason for Assignment",
            "fieldtype": "Small Text"
          },
          {
            "fieldname": "approved_by",
            "label": "Approved By",
            "fieldtype": "Link",
            "options": "User"
          },
          {
            "fieldname": "notes",
            "label": "Notes",
            "fieldtype": "Text Editor"
          }
        ],
        "permissions": [
          {
            "role": "K9 System Manager",
            "read": 1,
            "write": 1,
            "create": 1,
            "delete": 1,
            "submit": 1,
            "cancel": 1
          },
          {
            "role": "K9 Unit Commander",
            "read": 1,
            "write": 1,
            "create": 1,
            "submit": 1,
            "cancel": 1
          },
          {
            "role": "K9 Handler",
            "read": 1
          }
        ]
      }
    ],
    "logistics": [
      {
        "name": "K9 Feeding Log",
        "continued_fields": [
          {
            "fieldname": "section_inventory",
            "label": "Inventory",
            "fieldtype": "Section Break",
            "collapsible": 1
          },
          {
            "fieldname": "warehouse",
            "label": "Warehouse",
            "fieldtype": "Link",
            "options": "Warehouse"
          },
          {
            "fieldname": "stock_entry",
            "label": "Stock Entry",
            "fieldtype": "Link",
            "options": "Stock Entry",
            "read_only": 1
          }
        ]
      },
      {
        "name": "K9 Vehicle",
        "module": "K9 Logistics",
        "naming_rule": "By fieldname",
        "autoname": "field:vehicle_id",
        "is_submittable": false,
        "track_changes": true,
        "sort_field": "creation",
        "sort_order": "desc",
        "fields": [
          {
            "fieldname": "vehicle_id",
            "label": "Vehicle ID",
            "fieldtype": "Data",
            "reqd": 1,
            "unique": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "vehicle_type",
            "label": "Vehicle Type",
            "fieldtype": "Select",
            "options": "SUV\nSedan\nVan\nTruck\nMotorcycle\nOther",
            "reqd": 1,
            "in_list_view": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "make",
            "label": "Make",
            "fieldtype": "Data"
          },
          {
            "fieldname": "model",
            "label": "Model",
            "fieldtype": "Data"
          },
          {
            "fieldname": "year",
            "label": "Year",
            "fieldtype": "Int"
          },
          {
            "fieldname": "column_break_1",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "license_plate",
            "label": "License Plate",
            "fieldtype": "Data"
          },
          {
            "fieldname": "vin",
            "label": "VIN",
            "fieldtype": "Data"
          },
          {
            "fieldname": "status",
            "label": "Status",
            "fieldtype": "Select",
            "options": "Active\nMaintenance\nRetired",
            "default": "Active",
            "in_list_view": 1,
            "in_standard_filter": 1
          },
          {
            "fieldname": "assigned_handler",
            "label": "Assigned Handler",
            "fieldtype": "Link",
            "options": "Employee"
          },
          {
            "fieldname": "section_k9",
            "label": "K9 Compartment",
            "fieldtype": "Section Break"
          },
          {
            "fieldname": "has_k9_compartment",
            "label": "Has K9 Compartment",
            "fieldtype": "Check",
            "default": 1
          },
          {
            "fieldname": "heat_alarm_installed",
            "label": "Heat Alarm Installed",
            "fieldtype": "Check"
          },
          {
            "fieldname": "remote_door_release",
            "label": "Remote Door Release",
            "fieldtype": "Check"
          },
          {
            "fieldname": "column_break_k9",
            "fieldtype": "Column Break"
          },
          {
            "fieldname": "last_sanitization",
            "label": "Last Sanitization",
            "fieldtype": "Date"
          },
          {
            "fieldname": "next_maintenance_due",
            "label": "Next Maintenance Due",
            "fieldtype": "Date"
          },
          {
            "fieldname": "section_telematics",
            "label": "Telematics",
            "fieldtype": "Section Break",
            "collapsible": 1
          },
          {
            "fieldname": "gps_tracker_id",
            "label": "GPS Tracker ID",
            "fieldtype": "Data"
          },
          {
            "fieldname": "temp_sensor_id",
            "label": "Temperature Sensor ID",
            "fieldtype": "Data"
          },
          {
            "fieldname": "current_temperature",
            "label": "Current Temperature (°C)",
            "fieldtype": "Float",
            "read_only": 1
          },
          {
            "fieldname": "last_location",
            "label": "Last Known Location",
            "fieldtype": "Geolocation",
            "read_only": 1
          }
        ],
        "permissions": [
          {
            "role": "K9 System Manager",
            "read": 1,
            "write": 1,
            "create": 1,
            "delete": 1
          },
          {
            "role": "K9 Unit Commander",
            "read": 1,
            "write": 1,
            "create": 1
          },
          {
            "role": "K9 Quartermaster",
            "read": 1,
            "write": 1,
            "create": 1
          },
          {
            "role": "K9 Handler",
            "read": 1
          }
        ]
      }
    ],
    "child_tables": [
      {
        "name": "K9 Profile Specialization",
        "module": "K9 Management",
        "istable": 1,
        "fields": [
          {
            "fieldname": "specialization",
            "label": "Specialization",
            "fieldtype": "Link",
            "options": "K9 Specialization",
            "reqd": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "proficiency_level",
            "label": "Proficiency Level",
            "fieldtype": "Select",
            "options": "Beginner\nIntermediate\nAdvanced\nExpert",
            "in_list_view": 1
          },
          {
            "fieldname": "certified",
            "label": "Certified",
            "fieldtype": "Check",
            "in_list_view": 1
          },
          {
            "fieldname": "certification_date",
            "label": "Certification Date",
            "fieldtype": "Date"
          },
          {
            "fieldname": "certification_expiry",
            "label": "Certification Expiry",
            "fieldtype": "Date"
          }
        ]
      },
      {
        "name": "K9 Medication Item",
        "module": "K9 Health",
        "istable": 1,
        "fields": [
          {
            "fieldname": "medication_name",
            "label": "Medication",
            "fieldtype": "Data",
            "reqd": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "dosage",
            "label": "Dosage",
            "fieldtype": "Data",
            "in_list_view": 1
          },
          {
            "fieldname": "frequency",
            "label": "Frequency",
            "fieldtype": "Data",
            "in_list_view": 1
          },
          {
            "fieldname": "duration_days",
            "label": "Duration (Days)",
            "fieldtype": "Int",
            "in_list_view": 1
          },
          {
            "fieldname": "instructions",
            "label": "Instructions",
            "fieldtype": "Small Text"
          }
        ]
      },
      {
        "name": "K9 Medical Cost Item",
        "module": "K9 Health",
        "istable": 1,
        "fields": [
          {
            "fieldname": "description",
            "label": "Description",
            "fieldtype": "Data",
            "reqd": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "quantity",
            "label": "Qty",
            "fieldtype": "Float",
            "default": "1",
            "in_list_view": 1
          },
          {
            "fieldname": "rate",
            "label": "Rate",
            "fieldtype": "Currency",
            "in_list_view": 1
          },
          {
            "fieldname": "amount",
            "label": "Amount",
            "fieldtype": "Currency",
            "in_list_view": 1,
            "read_only": 1
          }
        ]
      },
      {
        "name": "K9 Training Aid Log Item",
        "module": "K9 Training",
        "istable": 1,
        "fields": [
          {
            "fieldname": "aid_type",
            "label": "Aid Type",
            "fieldtype": "Select",
            "options": "Narcotic\nExplosive\nCurrency\nArticle\nDecoy\nOther",
            "reqd": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "aid_description",
            "label": "Description",
            "fieldtype": "Data",
            "in_list_view": 1
          },
          {
            "fieldname": "quantity_weight",
            "label": "Quantity/Weight",
            "fieldtype": "Data",
            "in_list_view": 1
          },
          {
            "fieldname": "placement",
            "label": "Placement",
            "fieldtype": "Data"
          },
          {
            "fieldname": "hide_time_minutes",
            "label": "Hide Time (min)",
            "fieldtype": "Int"
          }
        ]
      },
      {
        "name": "K9 Response Time Item",
        "module": "K9 Training",
        "istable": 1,
        "fields": [
          {
            "fieldname": "trial_number",
            "label": "Trial #",
            "fieldtype": "Int",
            "reqd": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "response_time_seconds",
            "label": "Response Time (sec)",
            "fieldtype": "Float",
            "reqd": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "result",
            "label": "Result",
            "fieldtype": "Select",
            "options": "Success\nFail\nFalse Alert",
            "in_list_view": 1
          },
          {
            "fieldname": "notes",
            "label": "Notes",
            "fieldtype": "Data"
          }
        ]
      },
      {
        "name": "K9 Detection Item",
        "module": "K9 Operations",
        "istable": 1,
        "fields": [
          {
            "fieldname": "item_type",
            "label": "Type",
            "fieldtype": "Select",
            "options": "Narcotic\nExplosive\nCurrency\nFirearm\nContraband\nArticle\nOther",
            "reqd": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "item_description",
            "label": "Description",
            "fieldtype": "Data",
            "reqd": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "quantity",
            "label": "Quantity",
            "fieldtype": "Data",
            "in_list_view": 1
          },
          {
            "fieldname": "estimated_value",
            "label": "Est. Value",
            "fieldtype": "Currency"
          },
          {
            "fieldname": "location_found",
            "label": "Location Found",
            "fieldtype": "Data"
          }
        ]
      },
      {
        "name": "K9 Incident Party",
        "module": "K9 Operations",
        "istable": 1,
        "fields": [
          {
            "fieldname": "party_type",
            "label": "Type",
            "fieldtype": "Select",
            "options": "Suspect\nVictim\nWitness\nOfficer\nOther",
            "reqd": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "name",
            "label": "Name",
            "fieldtype": "Data",
            "in_list_view": 1
          },
          {
            "fieldname": "contact_info",
            "label": "Contact Info",
            "fieldtype": "Data"
          },
          {
            "fieldname": "description",
            "label": "Description",
            "fieldtype": "Small Text"
          }
        ]
      },
      {
        "name": "K9 Incident Injury",
        "module": "K9 Operations",
        "istable": 1,
        "fields": [
          {
            "fieldname": "injured_party",
            "label": "Injured Party",
            "fieldtype": "Select",
            "options": "Suspect\nHandler\nK9\nPublic\nOther",
            "reqd": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "injury_type",
            "label": "Injury Type",
            "fieldtype": "Data",
            "reqd": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "body_location",
            "label": "Body Location",
            "fieldtype": "Data",
            "in_list_view": 1
          },
          {
            "fieldname": "severity",
            "label": "Severity",
            "fieldtype": "Select",
            "options": "Minor\nModerate\nSerious\nCritical",
            "in_list_view": 1
          },
          {
            "fieldname": "treatment_provided",
            "label": "Treatment",
            "fieldtype": "Small Text"
          }
        ]
      },
      {
        "name": "K9 Incident Witness",
        "module": "K9 Operations",
        "istable": 1,
        "fields": [
          {
            "fieldname": "witness_name",
            "label": "Name",
            "fieldtype": "Data",
            "reqd": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "contact_phone",
            "label": "Phone",
            "fieldtype": "Data",
            "in_list_view": 1
          },
          {
            "fieldname": "contact_email",
            "label": "Email",
            "fieldtype": "Data"
          },
          {
            "fieldname": "relationship",
            "label": "Relationship",
            "fieldtype": "Data"
          },
          {
            "fieldname": "statement_obtained",
            "label": "Statement Obtained",
            "fieldtype": "Check",
            "in_list_view": 1
          }
        ]
      },
      {
        "name": "K9 Incident Action",
        "module": "K9 Operations",
        "istable": 1,
        "fields": [
          {
            "fieldname": "action_description",
            "label": "Action",
            "fieldtype": "Data",
            "reqd": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "assigned_to",
            "label": "Assigned To",
            "fieldtype": "Link",
            "options": "User",
            "in_list_view": 1
          },
          {
            "fieldname": "due_date",
            "label": "Due Date",
            "fieldtype": "Date",
            "in_list_view": 1
          },
          {
            "fieldname": "status",
            "label": "Status",
            "fieldtype": "Select",
            "options": "Pending\nIn Progress\nCompleted",
            "default": "Pending",
            "in_list_view": 1
          },
          {
            "fieldname": "completion_date",
            "label": "Completed On",
            "fieldtype": "Date"
          }
        ]
      },
      {
        "name": "K9 Diet Supplement Item",
        "module": "K9 Logistics",
        "istable": 1,
        "fields": [
          {
            "fieldname": "supplement_item",
            "label": "Supplement",
            "fieldtype": "Link",
            "options": "Item",
            "reqd": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "daily_amount",
            "label": "Daily Amount",
            "fieldtype": "Data",
            "in_list_view": 1
          },
          {
            "fieldname": "frequency",
            "label": "Frequency",
            "fieldtype": "Select",
            "options": "Daily\nTwice Daily\nWeekly\nAs Needed",
            "in_list_view": 1
          },
          {
            "fieldname": "notes",
            "label": "Notes",
            "fieldtype": "Small Text"
          }
        ]
      },
      {
        "name": "K9 Specialization Item",
        "module": "K9 Management",
        "istable": 1,
        "fields": [
          {
            "fieldname": "specialization",
            "label": "Specialization",
            "fieldtype": "Link",
            "options": "K9 Specialization",
            "reqd": 1,
            "in_list_view": 1
          }
        ]
      },
      {
        "name": "K9 Training Aid Item",
        "module": "K9 Training",
        "istable": 1,
        "fields": [
          {
            "fieldname": "aid_name",
            "label": "Aid Name",
            "fieldtype": "Data",
            "reqd": 1,
            "in_list_view": 1
          },
          {
            "fieldname": "aid_type",
            "label": "Type",
            "fieldtype": "Select",
            "options": "Narcotic\nExplosive\nCurrency\nScent Article\nDecoy\nOther",
            "in_list_view": 1
          },
          {
            "fieldname": "description",
            "label": "Description",
            "fieldtype": "Small Text"
          }
        ]
      }
    ]
  },
  "v16_server_script_notes": {
    "query_builder_migration": [
      "All frappe.get_all() and frappe.get_list() now use Query Builder backend",
      "Implicit ORDER BY changed from 'modified desc' to 'creation desc'",
      "Must explicitly specify order_by if different sorting needed",
      "Use frappe.qb for complex queries instead of frappe.db.sql when possible"
    ],
    "api_changes": [
      "State-changing API methods must use POST requests",
      "GET requests for state-changing methods will fail",
      "Use frappe.call with type: 'POST' in client-side code"
    ]
  },
  "server_scripts": [
    {
      "name": "K9 Profile - Calculate Age",
      "script_type": "DocType Event",
      "reference_doctype": "K9 Profile",
      "doctype_event": "Before Save",
      "enabled": true,
      "script": "from datetime import date\nfrom dateutil.relativedelta import relativedelta\n\nif doc.date_of_birth:\n    today = date.today()\n    dob = doc.date_of_birth\n    if isinstance(dob, str):\n        from frappe.utils import getdate\n        dob = getdate(dob)\n    rd = relativedelta(today, dob)\n    years = rd.years\n    months = rd.months\n    if years > 0:\n        doc.current_age = f\"{years} year{'s' if years != 1 else ''}, {months} month{'s' if months != 1 else ''}\"\n    else:\n        doc.current_age = f\"{months} month{'s' if months != 1 else ''}\"\n\nif doc.date_acquired:\n    acquired = doc.date_acquired\n    if isinstance(acquired, str):\n        from frappe.utils import getdate\n        acquired = getdate(acquired)\n    doc.total_service_days = (date.today() - acquired).days\n\nif doc.has_value_changed('status'):\n    doc.status_changed_on = frappe.utils.today()\n    doc.status_changed_by = frappe.session.user"
    },
    {
      "name": "K9 Weight Log - Calculate Variance",
      "script_type": "DocType Event",
      "reference_doctype": "K9 Weight Log",
      "doctype_event": "Before Save",
      "enabled": true,
      "script": "import frappe\n\nprevious_logs = frappe.get_all(\n    'K9 Weight Log',\n    filters={'k9_profile': doc.k9_profile, 'name': ['!=', doc.name or ''], 'date': ['<', doc.date]},\n    fields=['weight_kg'],\n    order_by='date desc',\n    limit=1\n)\n\nif previous_logs:\n    doc.previous_weight_kg = previous_logs[0].weight_kg\n    doc.weight_change_kg = round(doc.weight_kg - doc.previous_weight_kg, 2)\n    if doc.previous_weight_kg > 0:\n        doc.weight_change_percent = round((doc.weight_change_kg / doc.previous_weight_kg) * 100, 2)"
    },
    {
      "name": "K9 Training Log - Calculate Metrics",
      "script_type": "DocType Event",
      "reference_doctype": "K9 Training Log",
      "doctype_event": "Before Save",
      "enabled": true,
      "script": "from frappe.utils import time_diff_in_seconds\n\nif doc.start_time and doc.end_time:\n    diff_seconds = time_diff_in_seconds(doc.end_time, doc.start_time)\n    doc.duration_minutes = max(0, int(diff_seconds / 60))\n\nif doc.trials_conducted and doc.trials_conducted > 0:\n    doc.performance_score = round((doc.trials_successful / doc.trials_conducted) * 100, 2)\n\nif doc.response_times:\n    valid_times = [rt.response_time_seconds for rt in doc.response_times if rt.response_time_seconds]\n    if valid_times:\n        doc.average_response_time = round(sum(valid_times) / len(valid_times), 2)"
    },
    {
      "name": "K9 Deployment - Calculate Duration",
      "script_type": "DocType Event",
      "reference_doctype": "K9 Deployment",
      "doctype_event": "Before Save",
      "enabled": true,
      "script": "from frappe.utils import time_diff_in_seconds\n\nif doc.start_time and doc.end_time:\n    diff_seconds = time_diff_in_seconds(doc.end_time, doc.start_time)\n    doc.duration_minutes = max(0, int(diff_seconds / 60))\n\nif doc.use_of_force or doc.bite_incident:\n    doc.incident_report_required = 1\nelse:\n    doc.incident_report_required = 0"
    },
    {
      "name": "K9 Certification - Update Status",
      "script_type": "DocType Event",
      "reference_doctype": "K9 Certification",
      "doctype_event": "Before Save",
      "enabled": true,
      "script": "from frappe.utils import date_diff, today\n\nif doc.expiry_date:\n    days_remaining = date_diff(doc.expiry_date, today())\n    doc.days_until_expiry = days_remaining\n    if days_remaining < 0:\n        doc.status = 'Expired'\n    elif days_remaining <= 30:\n        doc.status = 'Expiring Soon'\n    else:\n        doc.status = 'Valid'"
    },
    {
      "name": "K9 Feeding Log - Prefill Diet",
      "script_type": "DocType Event",
      "reference_doctype": "K9 Feeding Log",
      "doctype_event": "Before Insert",
      "enabled": true,
      "script": "import frappe\n\nif doc.k9_profile:\n    diet_plan = frappe.get_all(\n        'K9 Diet Plan',\n        filters={'k9_profile': doc.k9_profile, 'is_active': 1, 'effective_from': ['<=', doc.feeding_date]},\n        fields=['name', 'primary_food_item', 'daily_amount_grams', 'meals_per_day'],\n        order_by='effective_from desc',\n        limit=1\n    )\n    if diet_plan:\n        plan = diet_plan[0]\n        doc.diet_plan = plan.name\n        if not doc.food_item:\n            doc.food_item = plan.primary_food_item\n        meals_per_day = plan.meals_per_day or 2\n        doc.planned_amount_grams = round(plan.daily_amount_grams / meals_per_day)\n        if not doc.actual_amount_grams:\n            doc.actual_amount_grams = doc.planned_amount_grams"
    },
    {
      "name": "K9 Medical Record - Calculate Costs",
      "script_type": "DocType Event",
      "reference_doctype": "K9 Medical Record",
      "doctype_event": "Before Save",
      "enabled": true,
      "script": "total = 0\nif doc.cost_items:\n    for item in doc.cost_items:\n        if item.quantity and item.rate:\n            item.amount = item.quantity * item.rate\n        if item.amount:\n            total += item.amount\ndoc.total_cost = total"
    }
  ],
  "scheduled_jobs": [
    {
      "name": "k9_certification_expiry_check",
      "method": "k9_management.tasks.check_certification_expiry",
      "frequency": "daily",
      "cron": "0 6 * * *"
    },
    {
      "name": "k9_vaccination_reminder",
      "method": "k9_management.tasks.send_vaccination_reminders",
      "frequency": "daily",
      "cron": "0 7 * * *"
    },
    {
      "name": "k9_stock_level_monitor",
      "method": "k9_management.tasks.check_stock_levels",
      "frequency": "daily",
      "cron": "0 8 * * *"
    },
    {
      "name": "k9_medical_leave_status_update",
      "method": "k9_management.tasks.update_medical_leave_status",
      "frequency": "daily",
      "cron": "0 1 * * *"
    },
    {
      "name": "k9_weekly_weight_trend_analysis",
      "method": "k9_management.tasks.analyze_weight_trends",
      "frequency": "weekly",
      "cron": "0 6 * * 1"
    },
    {
      "name": "k9_monthly_training_compliance_report",
      "method": "k9_management.tasks.generate_training_compliance_report",
      "frequency": "monthly",
      "cron": "0 6 1 * *"
    }
  ],
  "workflows": [
    {
      "name": "K9 Incident Report Workflow",
      "document_type": "K9 Incident Report",
      "is_active": 1,
      "workflow_state_field": "workflow_state",
      "states": [
        {
          "state": "Draft",
          "doc_status": 0,
          "allow_edit": "K9 Handler"
        },
        {
          "state": "Pending Commander Review",
          "doc_status": 0,
          "allow_edit": "K9 Unit Commander"
        },
        {
          "state": "Pending Legal Review",
          "doc_status": 0,
          "allow_edit": "K9 Legal"
        },
        {
          "state": "Closed",
          "doc_status": 1,
          "allow_edit": ""
        },
        {
          "state": "Rejected",
          "doc_status": 0,
          "allow_edit": "K9 Handler"
        }
      ],
      "transitions": [
        {
          "state": "Draft",
          "action": "Submit for Review",
          "next_state": "Pending Commander Review",
          "allowed": "K9 Handler"
        },
        {
          "state": "Pending Commander Review",
          "action": "Approve",
          "next_state": "Pending Legal Review",
          "allowed": "K9 Unit Commander",
          "condition": "doc.incident_type in ['Use of Force', 'Bite Incident', 'K9 Injury']"
        },
        {
          "state": "Pending Commander Review",
          "action": "Approve and Close",
          "next_state": "Closed",
          "allowed": "K9 Unit Commander"
        },
        {
          "state": "Pending Commander Review",
          "action": "Reject",
          "next_state": "Rejected",
          "allowed": "K9 Unit Commander"
        },
        {
          "state": "Pending Legal Review",
          "action": "Approve and Close",
          "next_state": "Closed",
          "allowed": "K9 Legal"
        },
        {
          "state": "Pending Legal Review",
          "action": "Reject",
          "next_state": "Rejected",
          "allowed": "K9 Legal"
        },
        {
          "state": "Rejected",
          "action": "Resubmit",
          "next_state": "Pending Commander Review",
          "allowed": "K9 Handler"
        }
      ]
    },
    {
      "name": "K9 Medical Leave Workflow",
      "document_type": "K9 Medical Leave",
      "is_active": 1,
      "workflow_state_field": "workflow_state",
      "states": [
        {
          "state": "Pending",
          "doc_status": 0,
          "allow_edit": "K9 Handler,K9 Veterinarian"
        },
        {
          "state": "Approved",
          "doc_status": 1,
          "allow_edit": ""
        },
        {
          "state": "Active",
          "doc_status": 1,
          "allow_edit": "K9 Veterinarian"
        },
        {
          "state": "Completed",
          "doc_status": 1,
          "allow_edit": ""
        },
        {
          "state": "Cancelled",
          "doc_status": 2,
          "allow_edit": ""
        }
      ],
      "transitions": [
        {
          "state": "Pending",
          "action": "Approve",
          "next_state": "Approved",
          "allowed": "K9 Veterinarian,K9 Unit Commander"
        },
        {
          "state": "Pending",
          "action": "Cancel",
          "next_state": "Cancelled",
          "allowed": "K9 Veterinarian,K9 Unit Commander"
        },
        {
          "state": "Active",
          "action": "Complete",
          "next_state": "Completed",
          "allowed": "K9 Veterinarian"
        }
      ]
    }
  ],
  "api_endpoints": [
    {
      "name": "get_k9_dashboard_data",
      "method": "k9_management.api.get_k9_dashboard_data",
      "allow_guest": false,
      "methods": [
        "GET"
      ]
    },
    {
      "name": "log_feeding",
      "method": "k9_management.api.log_feeding",
      "allow_guest": false,
      "methods": [
        "POST"
      ]
    },
    {
      "name": "start_deployment",
      "method": "k9_management.api.start_deployment",
      "allow_guest": false,
      "methods": [
        "POST"
      ]
    },
    {
      "name": "end_deployment",
      "method": "k9_management.api.end_deployment",
      "allow_guest": false,
      "methods": [
        "POST"
      ]
    },
    {
      "name": "get_k9_emergency_card",
      "method": "k9_management.api.get_k9_emergency_card",
      "allow_guest": true,
      "methods": [
        "GET"
      ]
    },
    {
      "name": "get_unit_readiness_dashboard",
      "method": "k9_management.api.get_unit_readiness_dashboard",
      "allow_guest": false,
      "methods": [
        "GET"
      ]
    }
  ],
  "reports": [
    {
      "name": "K9 Training Compliance Report",
      "report_type": "Script Report",
      "ref_doctype": "K9 Training Log",
      "module": "K9 Training"
    },
    {
      "name": "K9 Deployment Statistics",
      "report_type": "Script Report",
      "ref_doctype": "K9 Deployment",
      "module": "K9 Operations"
    },
    {
      "name": "K9 Health Summary",
      "report_type": "Script Report",
      "ref_doctype": "K9 Profile",
      "module": "K9 Health"
    },
    {
      "name": "K9 Certification Status",
      "report_type": "Script Report",
      "ref_doctype": "K9 Certification",
      "module": "K9 Training"
    },
    {
      "name": "K9 Court Pack Generator",
      "report_type": "Script Report",
      "ref_doctype": "K9 Profile",
      "module": "K9 Operations"
    }
  ],
  "v16_espresso_ui_config": {
    "design_system": "Espresso",
    "features": {
      "persistent_sidebar": true,
      "collapsible_sidebar": true,
      "app_switcher": true,
      "full_width_default": true,
      "dark_mode_support": true,
      "form_sidebar_right": true,
      "tab_url_support": true,
      "mobile_responsive": true
    },
    "color_palette": {
      "primary": "#1E3A5F",
      "secondary": "#2E7D32",
      "accent": "#F57C00",
      "danger": "#C62828"
    }
  },
  "print_formats": [
    {
      "name": "K9 Court Pack",
      "doc_type": "K9 Profile",
      "description": "Court testimony documentation package",
      "standard": "Yes",
      "v16_chrome_pdf": true
    },
    {
      "name": "K9 Emergency Medical Card",
      "doc_type": "K9 Profile",
      "description": "Emergency medical info card",
      "standard": "Yes"
    },
    {
      "name": "K9 Training Certificate",
      "doc_type": "K9 Certification",
      "description": "Formal certification document",
      "standard": "Yes"
    }
  ],
  "notifications": [
    {
      "name": "K9 Certification Expiring",
      "document_type": "K9 Certification",
      "event": "Days Before",
      "days_in_advance": 30
    },
    {
      "name": "K9 Vaccination Due",
      "document_type": "K9 Profile",
      "event": "Days Before",
      "days_in_advance": 7,
      "date_field": "next_vaccination_due"
    },
    {
      "name": "K9 Incident Report Submitted",
      "document_type": "K9 Incident Report",
      "event": "New"
    },
    {
      "name": "K9 Weight Alert",
      "document_type": "K9 Weight Log",
      "event": "New",
      "condition": "abs(doc.weight_change_percent or 0) > 5"
    }
  ],
  "hooks": {
    "app_name": "k9_management",
    "app_title": "K9 Management System",
    "app_publisher": "Coalesce Solutions",
    "app_description": "Enterprise Resource Planning for K9 Units",
    "app_email": "support@coalescesolutions.com",
    "app_license": "MIT",
    "required_apps": [
      "frappe",
      "erpnext",
      "hrms"
    ],
    "doc_events": {
      "K9 Weight Log": {
        "before_save": "k9_management.events.weight_log.calculate_variance",
        "after_insert": "k9_management.events.weight_log.update_profile_and_alert"
      },
      "K9 Training Log": {
        "validate": "k9_management.events.training_log.validate_k9_availability",
        "before_save": "k9_management.events.training_log.calculate_metrics",
        "on_submit": "k9_management.events.training_log.update_profile_stats"
      },
      "K9 Deployment": {
        "validate": "k9_management.events.deployment.validate_k9_availability",
        "before_save": "k9_management.events.deployment.calculate_duration",
        "on_submit": "k9_management.events.deployment.update_profile_stats"
      },
      "K9 Certification": {
        "before_save": "k9_management.events.certification.update_status",
        "on_submit": "k9_management.events.certification.update_profile_status"
      },
      "K9 Feeding Log": {
        "before_insert": "k9_management.events.feeding_log.prefill_from_diet_plan",
        "before_save": "k9_management.events.feeding_log.calculate_variance",
        "on_submit": "k9_management.events.feeding_log.create_stock_entry"
      },
      "K9 Medical Record": {
        "before_save": "k9_management.events.medical_record.calculate_costs",
        "on_submit": "k9_management.events.medical_record.update_profile"
      },
      "K9 Medical Leave": {
        "on_submit": "k9_management.events.medical_leave.update_k9_status"
      },
      "K9 Profile": {
        "before_save": "k9_management.events.k9_profile.calculate_age"
      }
    },
    "scheduler_events": {
      "daily": [
        "k9_management.tasks.check_certification_expiry",
        "k9_management.tasks.send_vaccination_reminders",
        "k9_management.tasks.check_stock_levels",
        "k9_management.tasks.update_medical_leave_status"
      ],
      "weekly": [
        "k9_management.tasks.analyze_weight_trends"
      ],
      "monthly": [
        "k9_management.tasks.generate_training_compliance_report"
      ]
    },
    "fixtures": [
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
        "dt": "K9 Vaccine Type"
      },
      {
        "dt": "K9 Specialization"
      },
      {
        "dt": "K9 Breed"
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
  },
  "fixtures_data": {
    "vaccine_types": [
      {
        "vaccine_name": "Rabies",
        "vaccine_code": "RAB",
        "category": "Required by Law",
        "validity_months": 12
      },
      {
        "vaccine_name": "Rabies (3-Year)",
        "vaccine_code": "RAB3",
        "category": "Required by Law",
        "validity_months": 36
      },
      {
        "vaccine_name": "DHPP (Distemper/Parvo)",
        "vaccine_code": "DHPP",
        "category": "Core",
        "validity_months": 12
      },
      {
        "vaccine_name": "Bordetella",
        "vaccine_code": "BORD",
        "category": "Non-Core",
        "validity_months": 6
      },
      {
        "vaccine_name": "Leptospirosis",
        "vaccine_code": "LEPTO",
        "category": "Non-Core",
        "validity_months": 12
      }
    ],
    "specializations": [
      {
        "specialization_name": "Narcotics Detection",
        "specialization_code": "NAR",
        "category": "Detection",
        "certification_validity_months": 12,
        "initial_training_hours": 240
      },
      {
        "specialization_name": "Explosives Detection",
        "specialization_code": "EXP",
        "category": "Detection",
        "certification_validity_months": 12,
        "initial_training_hours": 320
      },
      {
        "specialization_name": "Patrol / Apprehension",
        "specialization_code": "PAT",
        "category": "Patrol",
        "certification_validity_months": 12,
        "initial_training_hours": 400
      },
      {
        "specialization_name": "Tracking / Trailing",
        "specialization_code": "TRK",
        "category": "Tracking",
        "certification_validity_months": 12,
        "initial_training_hours": 200
      },
      {
        "specialization_name": "Search and Rescue",
        "specialization_code": "SAR",
        "category": "Search & Rescue",
        "certification_validity_months": 24,
        "initial_training_hours": 600
      }
    ],
    "breeds": [
      {
        "breed_name": "German Shepherd",
        "breed_group": "Herding",
        "average_lifespan_years": 11,
        "average_weight_male_kg": 34
      },
      {
        "breed_name": "Belgian Malinois",
        "breed_group": "Herding",
        "average_lifespan_years": 14,
        "average_weight_male_kg": 29
      },
      {
        "breed_name": "Dutch Shepherd",
        "breed_group": "Herding",
        "average_lifespan_years": 14,
        "average_weight_male_kg": 30
      },
      {
        "breed_name": "Labrador Retriever",
        "breed_group": "Sporting",
        "average_lifespan_years": 12,
        "average_weight_male_kg": 32
      },
      {
        "breed_name": "Bloodhound",
        "breed_group": "Hound",
        "average_lifespan_years": 10,
        "average_weight_male_kg": 50
      }
    ]
  },
  "mobile_app_config": {
    "app_name": "K9 Handler",
    "technology_stack": {
      "framework": "Vue 3",
      "ui_library": "Frappe UI",
      "state_management": "Pinia",
      "styling": "Tailwind CSS with Espresso preset",
      "offline_storage": "IndexedDB"
    },
    "colors": {
      "primary": "#1E3A5F",
      "secondary": "#2E7D32",
      "accent": "#F57C00"
    },
    "dark_mode": true,
    "offline_enabled": true,
    "screens": [
      "Home",
      "K9 Profile",
      "Log Feed",
      "Log Training",
      "Deployment",
      "Incident Report"
    ]
  },
  "v16_implementation_notes": {
    "breaking_changes_addressed": [
      "All frappe.get_all/get_list calls include explicit order_by parameter",
      "Default list sorting changed to 'creation desc' in all DocTypes",
      "All state-changing API endpoints use POST method only",
      "Map views use paginated rendering (20 items default)"
    ],
    "new_v16_features_utilized": [
      "Tab URL support for deep linking to form tabs",
      "Field-level data masking for sensitive fields",
      "Chrome-based PDF generation for print formats",
      "Improved workspace configuration with number cards and charts",
      "Persistent collapsible sidebar with app switcher",
      "Full-width form layout with right-positioned sidebar"
    ],
    "espresso_design_integration": [
      "Tailwind CSS with frappe-ui preset",
      "Custom color palette matching K9MS branding",
      "Dark mode support throughout",
      "Modern card-based workspace design",
      "Mobile-responsive layouts"
    ],
    "implementation_phases": [
      "Phase 1: Setup - Python >= 3.11, Node >= 18, Frappe v16, ERPNext v16, HRMS v16",
      "Phase 2: DocTypes - Create with v16 sort_field: creation, Tab Breaks for URL support",
      "Phase 3: Logic - Server scripts using Query Builder, POST-only API endpoints",
      "Phase 4: Frontend - Vue.js with Frappe UI, Tailwind Espresso preset, PWA offline",
      "Phase 5: Testing - Query Builder validation, API testing, data masking verification"
    ]
  }
}