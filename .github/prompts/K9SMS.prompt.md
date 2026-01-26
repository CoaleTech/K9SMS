---
agent: agent
---
# K9 Security Management System - Development Instructions

You are tasked with building a comprehensive K9 Security Management System for a global security firm. This system will be built on Frappe Framework and integrate seamlessly with ERPNext and HRMS.

## Project Architecture

### Application Structure
- **App Name:** k9_security
- **Modules:** K9 Management, K9 CRM, K9 Fleet, K9 Training, K9 Inventory, K9 Reports
- **Frontend:** Vue.js with Frappe UI components
- **Backend:** Frappe Framework with ERPNext/HRMS integration

---

## Phase 1: Application Scaffolding & Core Setup

### Step 1.1: Create Application Structure
```bash
# Use frappe_dev:scaffold_frappe_app
{
  "appName": "k9_security",
  "appTitle": "K9 Security Management System",
  "description": "Comprehensive K9 unit management for security operations",
  "includeFrontend": true,
  "modules": [
    "K9 Management",
    "K9 CRM",
    "K9 Fleet Management",
    "K9 Training",
    "K9 Inventory",
    "K9 Reports",
    "K9 Settings"
  ]
}
```

### Step 1.2: Configure Dependencies
Add to hooks.py:
```python
required_apps = ["erpnext", "hrms"]
```

---

## Phase 2: K9 Management Module - Core Dog Management

### Step 2.1: Create K9 Dog DocType
```javascript
// Use frappe_dev:create_doctype
{
  "appName": "k9_security",
  "doctypeName": "K9 Dog",
  "module": "K9 Management",
  "autoname": "field:tag_number",
  "isSubmittable": false,
  "fields": [
    // Basic Information
    {"fieldname": "dog_name", "label": "Dog Name", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
    {"fieldname": "tag_number", "label": "Tag Number", "fieldtype": "Data", "reqd": 1, "unique": 1, "in_list_view": 1},
    {"fieldname": "breed", "label": "Breed", "fieldtype": "Link", "options": "K9 Breed", "reqd": 1, "in_list_view": 1},
    {"fieldname": "date_of_birth", "label": "Date of Birth", "fieldtype": "Date", "reqd": 1},
    {"fieldname": "age", "label": "Age (Years)", "fieldtype": "Float", "read_only": 1},
    {"fieldname": "gender", "label": "Gender", "fieldtype": "Select", "options": "Male\nFemale", "reqd": 1},
    {"fieldname": "status", "label": "Status", "fieldtype": "Select", "options": "Active\nIn Training\nRetired\nMedical Leave\nDeceased", "default": "In Training", "in_list_view": 1, "in_standard_filter": 1},
    
    // Asset Integration
    {"fieldname": "section_asset", "label": "Asset Information", "fieldtype": "Section Break"},
    {"fieldname": "linked_asset", "label": "Linked Asset", "fieldtype": "Link", "options": "Asset", "description": "Link to ERPNext Asset"},
    {"fieldname": "asset_value", "label": "Asset Value", "fieldtype": "Currency"},
    {"fieldname": "acquisition_date", "label": "Acquisition Date", "fieldtype": "Date"},
    {"fieldname": "acquisition_cost", "label": "Acquisition Cost", "fieldtype": "Currency"},
    
    // Training & Specialization
    {"fieldname": "section_training", "label": "Training & Specialization", "fieldtype": "Section Break"},
    {"fieldname": "specializations", "label": "Specializations", "fieldtype": "Table", "options": "K9 Specialization"},
    {"fieldname": "training_level", "label": "Training Level", "fieldtype": "Select", "options": "Basic\nIntermediate\nAdvanced\nExpert"},
    {"fieldname": "certifications", "label": "Certifications", "fieldtype": "Small Text"},
    
    // Handler Assignment
    {"fieldname": "section_handler", "label": "Handler Assignment", "fieldtype": "Section Break"},
    {"fieldname": "current_handler", "label": "Current Handler", "fieldtype": "Link", "options": "Employee", "in_list_view": 1},
    {"fieldname": "handler_assigned_date", "label": "Handler Assigned Date", "fieldtype": "Date"},
    {"fieldname": "handler_history", "label": "Handler History", "fieldtype": "Table", "options": "K9 Handler History"},
    
    // Current Assignment
    {"fieldname": "section_assignment", "label": "Current Assignment", "fieldtype": "Section Break"},
    {"fieldname": "current_assignment", "label": "Current Assignment", "fieldtype": "Link", "options": "K9 Assignment"},
    {"fieldname": "assignment_start_date", "label": "Assignment Start Date", "fieldtype": "Date"},
    {"fieldname": "assignment_location", "label": "Assignment Location", "fieldtype": "Data"},
    
    // Health Management
    {"fieldname": "section_health", "label": "Health Management", "fieldtype": "Section Break"},
    {"fieldname": "current_weight", "label": "Current Weight (kg)", "fieldtype": "Float"},
    {"fieldname": "ideal_weight_range", "label": "Ideal Weight Range", "fieldtype": "Data"},
    {"fieldname": "last_vet_checkup", "label": "Last Vet Checkup", "fieldtype": "Date"},
    {"fieldname": "next_vet_checkup", "label": "Next Vet Checkup", "fieldtype": "Date"},
    {"fieldname": "vaccination_status", "label": "Vaccination Status", "fieldtype": "Select", "options": "Up to Date\nDue\nOverdue"},
    {"fieldname": "medical_conditions", "label": "Medical Conditions", "fieldtype": "Small Text"},
    {"fieldname": "allergies", "label": "Allergies", "fieldtype": "Small Text"},
    
    // Food Management
    {"fieldname": "section_food", "label": "Food Management", "fieldtype": "Section Break"},
    {"fieldname": "daily_food_requirement", "label": "Daily Food Requirement (kg)", "fieldtype": "Float"},
    {"fieldname": "diet_type", "label": "Diet Type", "fieldtype": "Link", "options": "K9 Diet Type"},
    {"fieldname": "feeding_schedule", "label": "Feeding Schedule", "fieldtype": "Small Text"},
    
    // Notes & Attachments
    {"fieldname": "section_notes", "label": "Notes & Documentation", "fieldtype": "Section Break"},
    {"fieldname": "notes", "label": "Notes", "fieldtype": "Text Editor"},
    {"fieldname": "photo", "label": "Photo", "fieldtype": "Attach Image"}
  ]
}
```

### Step 2.2: Create K9 Health Record DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Health Record",
  "module": "K9 Management",
  "autoname": "naming_series:",
  "isSubmittable": true,
  "fields": [
    {"fieldname": "naming_series", "label": "Series", "fieldtype": "Select", "options": "K9-HEALTH-.YYYY.-", "default": "K9-HEALTH-.YYYY.-"},
    {"fieldname": "dog", "label": "Dog", "fieldtype": "Link", "options": "K9 Dog", "reqd": 1, "in_list_view": 1},
    {"fieldname": "dog_name", "label": "Dog Name", "fieldtype": "Data", "fetch_from": "dog.dog_name", "read_only": 1, "in_list_view": 1},
    {"fieldname": "date", "label": "Date", "fieldtype": "Date", "reqd": 1, "default": "Today", "in_list_view": 1},
    {"fieldname": "record_type", "label": "Record Type", "fieldtype": "Select", "options": "Veterinary Visit\nVaccination\nMedical Treatment\nSurgery\nInjury\nRoutine Checkup", "reqd": 1, "in_list_view": 1},
    
    {"fieldname": "section_details", "label": "Details", "fieldtype": "Section Break"},
    {"fieldname": "veterinarian", "label": "Veterinarian", "fieldtype": "Data"},
    {"fieldname": "clinic", "label": "Clinic/Hospital", "fieldtype": "Data"},
    {"fieldname": "diagnosis", "label": "Diagnosis", "fieldtype": "Text Editor"},
    {"fieldname": "treatment", "label": "Treatment", "fieldtype": "Text Editor"},
    {"fieldname": "medications", "label": "Medications", "fieldtype": "Table", "options": "K9 Medication"},
    {"fieldname": "follow_up_required", "label": "Follow-up Required", "fieldtype": "Check"},
    {"fieldname": "follow_up_date", "label": "Follow-up Date", "fieldtype": "Date"},
    
    {"fieldname": "section_vitals", "label": "Vitals", "fieldtype": "Section Break"},
    {"fieldname": "weight", "label": "Weight (kg)", "fieldtype": "Float"},
    {"fieldname": "temperature", "label": "Temperature (°C)", "fieldtype": "Float"},
    {"fieldname": "heart_rate", "label": "Heart Rate (bpm)", "fieldtype": "Int"},
    
    {"fieldname": "section_cost", "label": "Cost Information", "fieldtype": "Section Break"},
    {"fieldname": "cost", "label": "Cost", "fieldtype": "Currency"},
    {"fieldname": "expense_claim", "label": "Expense Claim", "fieldtype": "Link", "options": "Expense Claim"},
    
    {"fieldname": "notes", "label": "Notes", "fieldtype": "Text Editor"},
    {"fieldname": "attachments", "label": "Attachments", "fieldtype": "Table", "options": "K9 Health Record Attachment"}
  ]
}
```

### Step 2.3: Create K9 Weight Log DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Weight Log",
  "module": "K9 Management",
  "autoname": "hash",
  "fields": [
    {"fieldname": "dog", "label": "Dog", "fieldtype": "Link", "options": "K9 Dog", "reqd": 1, "in_list_view": 1},
    {"fieldname": "date", "label": "Date", "fieldtype": "Datetime", "reqd": 1, "default": "Now", "in_list_view": 1},
    {"fieldname": "weight", "label": "Weight (kg)", "fieldtype": "Float", "reqd": 1, "in_list_view": 1},
    {"fieldname": "recorded_by", "label": "Recorded By", "fieldtype": "Link", "options": "User"},
    {"fieldname": "notes", "label": "Notes", "fieldtype": "Small Text"}
  ]
}
```

### Step 2.4: Create K9 Vet Appointment DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Vet Appointment",
  "module": "K9 Management",
  "autoname": "naming_series:",
  "fields": [
    {"fieldname": "naming_series", "label": "Series", "fieldtype": "Select", "options": "K9-VET-.YYYY.-", "default": "K9-VET-.YYYY.-"},
    {"fieldname": "dog", "label": "Dog", "fieldtype": "Link", "options": "K9 Dog", "reqd": 1, "in_list_view": 1},
    {"fieldname": "dog_name", "label": "Dog Name", "fieldtype": "Data", "fetch_from": "dog.dog_name", "read_only": 1},
    {"fieldname": "appointment_date", "label": "Appointment Date", "fieldtype": "Datetime", "reqd": 1, "in_list_view": 1},
    {"fieldname": "appointment_type", "label": "Appointment Type", "fieldtype": "Select", "options": "Routine Checkup\nVaccination\nFollow-up\nEmergency\nSurgery", "reqd": 1, "in_list_view": 1},
    {"fieldname": "status", "label": "Status", "fieldtype": "Select", "options": "Scheduled\nConfirmed\nCompleted\nCancelled\nNo Show", "default": "Scheduled", "in_list_view": 1},
    
    {"fieldname": "section_clinic", "label": "Clinic Information", "fieldtype": "Section Break"},
    {"fieldname": "veterinarian", "label": "Veterinarian", "fieldtype": "Data"},
    {"fieldname": "clinic", "label": "Clinic/Hospital", "fieldtype": "Data"},
    {"fieldname": "clinic_contact", "label": "Clinic Contact", "fieldtype": "Data"},
    {"fieldname": "clinic_address", "label": "Clinic Address", "fieldtype": "Small Text"},
    
    {"fieldname": "reason", "label": "Reason", "fieldtype": "Text Editor"},
    {"fieldname": "notes", "label": "Notes", "fieldtype": "Text Editor"},
    {"fieldname": "health_record", "label": "Health Record", "fieldtype": "Link", "options": "K9 Health Record", "description": "Created after appointment completion"}
  ]
}
```

---

## Phase 3: K9 Training Module

### Step 3.1: Create K9 Training Schedule DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Training Schedule",
  "module": "K9 Training",
  "autoname": "naming_series:",
  "isSubmittable": true,
  "fields": [
    {"fieldname": "naming_series", "label": "Series", "fieldtype": "Select", "options": "K9-TRN-.YYYY.-", "default": "K9-TRN-.YYYY.-"},
    {"fieldname": "title", "label": "Title", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
    {"fieldname": "training_program", "label": "Training Program", "fieldtype": "Link", "options": "K9 Training Program", "reqd": 1},
    {"fieldname": "from_date", "label": "From Date", "fieldtype": "Date", "reqd": 1, "in_list_view": 1},
    {"fieldname": "to_date", "label": "To Date", "fieldtype": "Date", "reqd": 1, "in_list_view": 1},
    {"fieldname": "status", "label": "Status", "fieldtype": "Select", "options": "Scheduled\nIn Progress\nCompleted\nCancelled", "default": "Scheduled", "in_list_view": 1},
    
    {"fieldname": "section_dogs", "label": "Dogs", "fieldtype": "Section Break"},
    {"fieldname": "dogs", "label": "Dogs", "fieldtype": "Table", "options": "K9 Training Schedule Dog"},
    
    {"fieldname": "section_trainers", "label": "Trainers", "fieldtype": "Section Break"},
    {"fieldname": "primary_trainer", "label": "Primary Trainer", "fieldtype": "Link", "options": "Employee", "reqd": 1},
    {"fieldname": "assistant_trainers", "label": "Assistant Trainers", "fieldtype": "Table", "options": "K9 Training Schedule Trainer"},
    
    {"fieldname": "section_details", "label": "Details", "fieldtype": "Section Break"},
    {"fieldname": "location", "label": "Location", "fieldtype": "Data"},
    {"fieldname": "training_activities", "label": "Training Activities", "fieldtype": "Table", "options": "K9 Training Activity"},
    
    {"fieldname": "notes", "label": "Notes", "fieldtype": "Text Editor"}
  ]
}
```

### Step 3.2: Create K9 Training Test DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Training Test",
  "module": "K9 Training",
  "autoname": "naming_series:",
  "isSubmittable": true,
  "fields": [
    {"fieldname": "naming_series", "label": "Series", "fieldtype": "Select", "options": "K9-TEST-.YYYY.-", "default": "K9-TEST-.YYYY.-"},
    {"fieldname": "dog", "label": "Dog", "fieldtype": "Link", "options": "K9 Dog", "reqd": 1, "in_list_view": 1},
    {"fieldname": "dog_name", "label": "Dog Name", "fieldtype": "Data", "fetch_from": "dog.dog_name", "read_only": 1},
    {"fieldname": "test_date", "label": "Test Date", "fieldtype": "Date", "reqd": 1, "in_list_view": 1},
    {"fieldname": "test_type", "label": "Test Type", "fieldtype": "Link", "options": "K9 Test Type", "reqd": 1, "in_list_view": 1},
    {"fieldname": "specialization", "label": "Specialization", "fieldtype": "Link", "options": "K9 Specialization Type"},
    
    {"fieldname": "section_evaluator", "label": "Evaluator", "fieldtype": "Section Break"},
    {"fieldname": "evaluator", "label": "Evaluator", "fieldtype": "Link", "options": "Employee", "reqd": 1},
    {"fieldname": "handler_present", "label": "Handler Present", "fieldtype": "Link", "options": "Employee"},
    
    {"fieldname": "section_results", "label": "Test Results", "fieldtype": "Section Break"},
    {"fieldname": "overall_score", "label": "Overall Score (%)", "fieldtype": "Float", "in_list_view": 1},
    {"fieldname": "result", "label": "Result", "fieldtype": "Select", "options": "Pass\nFail\nNeeds Improvement", "in_list_view": 1},
    {"fieldname": "test_criteria", "label": "Test Criteria", "fieldtype": "Table", "options": "K9 Test Criteria"},
    
    {"fieldname": "section_feedback", "label": "Feedback", "fieldtype": "Section Break"},
    {"fieldname": "strengths", "label": "Strengths", "fieldtype": "Text Editor"},
    {"fieldname": "weaknesses", "label": "Areas for Improvement", "fieldtype": "Text Editor"},
    {"fieldname": "recommendations", "label": "Recommendations", "fieldtype": "Text Editor"},
    
    {"fieldname": "certification", "label": "Certification Issued", "fieldtype": "Data"},
    {"fieldname": "certification_date", "label": "Certification Date", "fieldtype": "Date"},
    {"fieldname": "certificate_attachment", "label": "Certificate", "fieldtype": "Attach"}
  ]
}
```

---

## Phase 4: K9 CRM Module - Client & Assignment Management

### Step 4.1: Create K9 Assignment DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Assignment",
  "module": "K9 CRM",
  "autoname": "naming_series:",
  "isSubmittable": true,
  "fields": [
    {"fieldname": "naming_series", "label": "Series", "fieldtype": "Select", "options": "K9-ASN-.YYYY.-", "default": "K9-ASN-.YYYY.-"},
    {"fieldname": "title", "label": "Assignment Title", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
    
    // ERPNext Customer Integration
    {"fieldname": "section_client", "label": "Client Information", "fieldtype": "Section Break"},
    {"fieldname": "customer", "label": "Customer", "fieldtype": "Link", "options": "Customer", "reqd": 1, "in_list_view": 1},
    {"fieldname": "customer_name", "label": "Customer Name", "fieldtype": "Data", "fetch_from": "customer.customer_name", "read_only": 1},
    {"fieldname": "contact_person", "label": "Contact Person", "fieldtype": "Link", "options": "Contact"},
    {"fieldname": "contact_email", "label": "Contact Email", "fieldtype": "Data", "fetch_from": "contact_person.email_id", "read_only": 1},
    {"fieldname": "contact_phone", "label": "Contact Phone", "fieldtype": "Data", "fetch_from": "contact_person.phone", "read_only": 1},
    
    // Location & Site Details
    {"fieldname": "section_location", "label": "Location Details", "fieldtype": "Section Break"},
    {"fieldname": "site_name", "label": "Site Name", "fieldtype": "Data", "reqd": 1},
    {"fieldname": "site_address", "label": "Site Address", "fieldtype": "Small Text", "reqd": 1},
    {"fieldname": "gps_latitude", "label": "GPS Latitude", "fieldtype": "Float", "precision": 8},
    {"fieldname": "gps_longitude", "label": "GPS Longitude", "fieldtype": "Float", "precision": 8},
    {"fieldname": "location_map", "label": "Location Map", "fieldtype": "Geolocation"},
    
    // Assignment Dates
    {"fieldname": "section_dates", "label": "Assignment Period", "fieldtype": "Section Break"},
    {"fieldname": "start_date", "label": "Start Date", "fieldtype": "Date", "reqd": 1, "in_list_view": 1},
    {"fieldname": "end_date", "label": "End Date", "fieldtype": "Date"},
    {"fieldname": "status", "label": "Status", "fieldtype": "Select", "options": "Draft\nActive\nCompleted\nCancelled\nOn Hold", "default": "Draft", "in_list_view": 1},
    
    // Dogs Assigned
    {"fieldname": "section_dogs", "label": "Dogs Assigned", "fieldtype": "Section Break"},
    {"fieldname": "dogs", "label": "Dogs", "fieldtype": "Table", "options": "K9 Assignment Dog"},
    
    // Handlers Assigned
    {"fieldname": "section_handlers", "label": "Handlers Assigned", "fieldtype": "Section Break"},
    {"fieldname": "primary_handler", "label": "Primary Handler", "fieldtype": "Link", "options": "Employee"},
    {"fieldname": "additional_handlers", "label": "Additional Handlers", "fieldtype": "Table", "options": "K9 Assignment Handler"},
    
    // Commercial Terms (ERPNext Sales Integration)
    {"fieldname": "section_commercial", "label": "Commercial Terms", "fieldtype": "Section Break"},
    {"fieldname": "sales_order", "label": "Sales Order", "fieldtype": "Link", "options": "Sales Order"},
    {"fieldname": "contract_value", "label": "Contract Value", "fieldtype": "Currency", "reqd": 1},
    {"fieldname": "billing_frequency", "label": "Billing Frequency", "fieldtype": "Select", "options": "Daily\nWeekly\nMonthly\nOne-time"},
    {"fieldname": "rate_per_dog_per_day", "label": "Rate per Dog per Day", "fieldtype": "Currency"},
    
    // Shift & Schedule
    {"fieldname": "section_schedule", "label": "Schedule", "fieldtype": "Section Break"},
    {"fieldname": "shift_type", "label": "Shift Type", "fieldtype": "Select", "options": "Day\nNight\n24 Hours\nRotating"},
    {"fieldname": "shift_start_time", "label": "Shift Start Time", "fieldtype": "Time"},
    {"fieldname": "shift_end_time", "label": "Shift End Time", "fieldtype": "Time"},
    
    // Requirements
    {"fieldname": "section_requirements", "label": "Requirements", "fieldtype": "Section Break"},
    {"fieldname": "specialization_required", "label": "Specialization Required", "fieldtype": "Link", "options": "K9 Specialization Type"},
    {"fieldname": "special_requirements", "label": "Special Requirements", "fieldtype": "Text Editor"},
    
    {"fieldname": "notes", "label": "Notes", "fieldtype": "Text Editor"}
  ]
}
```

### Step 4.2: Create K9 Customer Analytics Dashboard (Vue.js)
```javascript
// Use frappe_dev:create_page_template
{
  "pageName": "K9CustomerAnalytics",
  "pageType": "dashboard",
  "doctype": "Customer",
  "features": ["filters", "export"],
  "includeStore": true
}
```

---

## Phase 5: K9 Fleet Management Module

### Step 5.1: Create K9 Fleet Vehicle DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Fleet Vehicle",
  "module": "K9 Fleet Management",
  "autoname": "field:vehicle_number",
  "fields": [
    {"fieldname": "vehicle_number", "label": "Vehicle Number", "fieldtype": "Data", "reqd": 1, "unique": 1, "in_list_view": 1},
    {"fieldname": "vehicle_type", "label": "Vehicle Type", "fieldtype": "Select", "options": "Transport Truck\nPatrol Vehicle\nMobile Unit\nSupport Vehicle", "reqd": 1, "in_list_view": 1},
    {"fieldname": "make", "label": "Make", "fieldtype": "Data"},
    {"fieldname": "model", "label": "Model", "fieldtype": "Data"},
    {"fieldname": "year", "label": "Year", "fieldtype": "Int"},
    {"fieldname": "status", "label": "Status", "fieldtype": "Select", "options": "Active\nUnder Maintenance\nOut of Service\nRetired", "default": "Active", "in_list_view": 1},
    
    // Asset Integration
    {"fieldname": "section_asset", "label": "Asset Information", "fieldtype": "Section Break"},
    {"fieldname": "linked_asset", "label": "Linked Asset", "fieldtype": "Link", "options": "Asset"},
    {"fieldname": "purchase_date", "label": "Purchase Date", "fieldtype": "Date"},
    {"fieldname": "purchase_cost", "label": "Purchase Cost", "fieldtype": "Currency"},
    
    // Capacity
    {"fieldname": "section_capacity", "label": "Capacity", "fieldtype": "Section Break"},
    {"fieldname": "dog_capacity", "label": "Dog Capacity", "fieldtype": "Int", "reqd": 1},
    {"fieldname": "handler_capacity", "label": "Handler Capacity", "fieldtype": "Int"},
    {"fieldname": "equipment_capacity", "label": "Equipment Capacity (kg)", "fieldtype": "Float"},
    
    // Current Assignment
    {"fieldname": "section_assignment", "label": "Current Assignment", "fieldtype": "Section Break"},
    {"fieldname": "current_driver", "label": "Current Driver", "fieldtype": "Link", "options": "Employee"},
    {"fieldname": "assigned_location", "label": "Assigned Location", "fieldtype": "Data"},
    
    // Maintenance
    {"fieldname": "section_maintenance", "label": "Maintenance", "fieldtype": "Section Break"},
    {"fieldname": "last_service_date", "label": "Last Service Date", "fieldtype": "Date"},
    {"fieldname": "next_service_date", "label": "Next Service Date", "fieldtype": "Date"},
    {"fieldname": "service_interval_km", "label": "Service Interval (km)", "fieldtype": "Int"},
    {"fieldname": "current_mileage", "label": "Current Mileage (km)", "fieldtype": "Float"},
    
    // Insurance & Registration
    {"fieldname": "section_documents", "label": "Documents", "fieldtype": "Section Break"},
    {"fieldname": "registration_number", "label": "Registration Number", "fieldtype": "Data"},
    {"fieldname": "insurance_policy", "label": "Insurance Policy Number", "fieldtype": "Data"},
    {"fieldname": "insurance_expiry", "label": "Insurance Expiry", "fieldtype": "Date"},
    {"fieldname": "fitness_certificate_expiry", "label": "Fitness Certificate Expiry", "fieldtype": "Date"},
    
    {"fieldname": "notes", "label": "Notes", "fieldtype": "Text Editor"}
  ]
}
```

### Step 5.2: Create K9 Fleet Trip DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Fleet Trip",
  "module": "K9 Fleet Management",
  "autoname": "naming_series:",
  "isSubmittable": true,
  "fields": [
    {"fieldname": "naming_series", "label": "Series", "fieldtype": "Select", "options": "K9-TRIP-.YYYY.-", "default": "K9-TRIP-.YYYY.-"},
    {"fieldname": "vehicle", "label": "Vehicle", "fieldtype": "Link", "options": "K9 Fleet Vehicle", "reqd": 1, "in_list_view": 1},
    {"fieldname": "driver", "label": "Driver", "fieldtype": "Link", "options": "Employee", "reqd": 1, "in_list_view": 1},
    
    {"fieldname": "section_dates", "label": "Trip Details", "fieldtype": "Section Break"},
    {"fieldname": "trip_date", "label": "Trip Date", "fieldtype": "Date", "reqd": 1, "default": "Today", "in_list_view": 1},
    {"fieldname": "start_time", "label": "Start Time", "fieldtype": "Datetime", "reqd": 1},
    {"fieldname": "end_time", "label": "End Time", "fieldtype": "Datetime"},
    {"fieldname": "status", "label": "Status", "fieldtype": "Select", "options": "Scheduled\nIn Progress\nCompleted\nCancelled", "default": "Scheduled", "in_list_view": 1},
    
    // Route
    {"fieldname": "section_route", "label": "Route", "fieldtype": "Section Break"},
    {"fieldname": "origin", "label": "Origin", "fieldtype": "Data", "reqd": 1},
    {"fieldname": "origin_gps", "label": "Origin GPS", "fieldtype": "Geolocation"},
    {"fieldname": "destination", "label": "Destination", "fieldtype": "Data", "reqd": 1},
    {"fieldname": "destination_gps", "label": "Destination GPS", "fieldtype": "Geolocation"},
    {"fieldname": "distance_km", "label": "Distance (km)", "fieldtype": "Float"},
    
    // Dogs & Handlers
    {"fieldname": "section_passengers", "label": "Dogs & Handlers", "fieldtype": "Section Break"},
    {"fieldname": "dogs_transported", "label": "Dogs", "fieldtype": "Table", "options": "K9 Fleet Trip Dog"},
    {"fieldname": "handlers", "label": "Handlers", "fieldtype": "Table", "options": "K9 Fleet Trip Handler"},
    
    // Fuel & Costs
    {"fieldname": "section_fuel", "label": "Fuel & Costs", "fieldtype": "Section Break"},
    {"fieldname": "start_mileage", "label": "Start Mileage (km)", "fieldtype": "Float"},
    {"fieldname": "end_mileage", "label": "End Mileage (km)", "fieldtype": "Float"},
    {"fieldname": "fuel_consumed", "label": "Fuel Consumed (L)", "fieldtype": "Float"},
    {"fieldname": "fuel_cost", "label": "Fuel Cost", "fieldtype": "Currency"},
    {"fieldname": "toll_charges", "label": "Toll Charges", "fieldtype": "Currency"},
    {"fieldname": "other_expenses", "label": "Other Expenses", "fieldtype": "Currency"},
    {"fieldname": "total_cost", "label": "Total Cost", "fieldtype": "Currency", "read_only": 1},
    
    // Assignment Link
    {"fieldname": "section_assignment", "label": "Assignment", "fieldtype": "Section Break"},
    {"fieldname": "related_assignment", "label": "Related Assignment", "fieldtype": "Link", "options": "K9 Assignment"},
    
    {"fieldname": "notes", "label": "Notes", "fieldtype": "Text Editor"}
  ]
}
```

### Step 5.3: Create K9 Fleet Maintenance DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Fleet Maintenance",
  "module": "K9 Fleet Management",
  "autoname": "naming_series:",
  "isSubmittable": true,
  "fields": [
    {"fieldname": "naming_series", "label": "Series", "fieldtype": "Select", "options": "K9-MAINT-.YYYY.-", "default": "K9-MAINT-.YYYY.-"},
    {"fieldname": "vehicle", "label": "Vehicle", "fieldtype": "Link", "options": "K9 Fleet Vehicle", "reqd": 1, "in_list_view": 1},
    {"fieldname": "maintenance_date", "label": "Maintenance Date", "fieldtype": "Date", "reqd": 1, "default": "Today", "in_list_view": 1},
    {"fieldname": "maintenance_type", "label": "Maintenance Type", "fieldtype": "Select", "options": "Routine Service\nRepair\nBreakdown\nInspection\nOil Change\nTire Replacement\nOther", "reqd": 1, "in_list_view": 1},
    {"fieldname": "status", "label": "Status", "fieldtype": "Select", "options": "Scheduled\nIn Progress\nCompleted", "default": "Scheduled", "in_list_view": 1},
    
    {"fieldname": "section_details", "label": "Details", "fieldtype": "Section Break"},
    {"fieldname": "mileage_at_maintenance", "label": "Mileage at Maintenance (km)", "fieldtype": "Float"},
    {"fieldname": "service_provider", "label": "Service Provider", "fieldtype": "Link", "options": "Supplier"},
    {"fieldname": "mechanic", "label": "Mechanic", "fieldtype": "Data"},
    
    {"fieldname": "maintenance_items", "label": "Maintenance Items", "fieldtype": "Table", "options": "K9 Fleet Maintenance Item"},
    
    {"fieldname": "section_cost", "label": "Cost", "fieldtype": "Section Break"},
    {"fieldname": "labor_cost", "label": "Labor Cost", "fieldtype": "Currency"},
    {"fieldname": "parts_cost", "label": "Parts Cost", "fieldtype": "Currency"},
    {"fieldname": "total_cost", "label": "Total Cost", "fieldtype": "Currency", "read_only": 1},
    
    {"fieldname": "expense_claim", "label": "Expense Claim", "fieldtype": "Link", "options": "Expense Claim"},
    
    {"fieldname": "description", "label": "Description", "fieldtype": "Text Editor"},
    {"fieldname": "recommendations", "label": "Recommendations", "fieldtype": "Text Editor"}
  ]
}
```

### Step 5.4: Create K9 Fuel Log DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Fuel Log",
  "module": "K9 Fleet Management",
  "autoname": "naming_series:",
  "fields": [
    {"fieldname": "naming_series", "label": "Series", "fieldtype": "Select", "options": "K9-FUEL-.YYYY.-", "default": "K9-FUEL-.YYYY.-"},
    {"fieldname": "vehicle", "label": "Vehicle", "fieldtype": "Link", "options": "K9 Fleet Vehicle", "reqd": 1, "in_list_view": 1},
    {"fieldname": "date", "label": "Date", "fieldtype": "Date", "reqd": 1, "default": "Today", "in_list_view": 1},
    {"fieldname": "driver", "label": "Driver", "fieldtype": "Link", "options": "Employee"},
    
    {"fieldname": "section_fuel", "label": "Fuel Details", "fieldtype": "Section Break"},
    {"fieldname": "fuel_type", "label": "Fuel Type", "fieldtype": "Select", "options": "Petrol\nDiesel", "reqd": 1},
    {"fieldname": "quantity_liters", "label": "Quantity (Liters)", "fieldtype": "Float", "reqd": 1, "in_list_view": 1},
    {"fieldname": "rate_per_liter", "label": "Rate per Liter", "fieldtype": "Currency", "reqd": 1},
    {"fieldname": "total_cost", "label": "Total Cost", "fieldtype": "Currency", "read_only": 1},
    
    {"fieldname": "section_mileage", "label": "Mileage", "fieldtype": "Section Break"},
    {"fieldname": "current_mileage", "label": "Current Mileage (km)", "fieldtype": "Float", "reqd": 1},
    {"fieldname": "previous_mileage", "label": "Previous Mileage (km)", "fieldtype": "Float"},
    {"fieldname": "distance_covered", "label": "Distance Covered (km)", "fieldtype": "Float", "read_only": 1},
    {"fieldname": "fuel_efficiency", "label": "Fuel Efficiency (km/L)", "fieldtype": "Float", "read_only": 1},
    
    {"fieldname": "section_station", "label": "Fuel Station", "fieldtype": "Section Break"},
    {"fieldname": "fuel_station", "label": "Fuel Station", "fieldtype": "Data"},
    {"fieldname": "receipt_number", "label": "Receipt Number", "fieldtype": "Data"},
    {"fieldname": "receipt_attachment", "label": "Receipt", "fieldtype": "Attach"},
    
    {"fieldname": "trip", "label": "Related Trip", "fieldtype": "Link", "options": "K9 Fleet Trip"},
    {"fieldname": "notes", "label": "Notes", "fieldtype": "Small Text"}
  ]
}
```

---

## Phase 6: K9 Equipment & Inventory Management

### Step 6.1: Create K9 Equipment DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Equipment",
  "module": "K9 Inventory",
  "autoname": "field:equipment_code",
  "fields": [
    {"fieldname": "equipment_code", "label": "Equipment Code", "fieldtype": "Data", "reqd": 1, "unique": 1, "in_list_view": 1},
    {"fieldname": "equipment_name", "label": "Equipment Name", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
    {"fieldname": "equipment_type", "label": "Equipment Type", "fieldtype": "Select", "options": "Training Equipment\nSafety Gear\nTracking Device\nCollar\nLeash\nHarness\nMuzzle\nProtective Vest\nFeeding Equipment\nGrooming Equipment\nOther", "reqd": 1, "in_list_view": 1},
    
    // Asset Integration
    {"fieldname": "section_asset", "label": "Asset Information", "fieldtype": "Section Break"},
    {"fieldname": "linked_asset", "label": "Linked Asset", "fieldtype": "Link", "options": "Asset"},
    {"fieldname": "item", "label": "Linked Item", "fieldtype": "Link", "options": "Item", "description": "Link to ERPNext Item master"},
    
    {"fieldname": "section_details", "label": "Details", "fieldtype": "Section Break"},
    {"fieldname": "manufacturer", "label": "Manufacturer", "fieldtype": "Data"},
    {"fieldname": "model_number", "label": "Model Number", "fieldtype": "Data"},
    {"fieldname": "purchase_date", "label": "Purchase Date", "fieldtype": "Date"},
    {"fieldname": "purchase_cost", "label": "Purchase Cost", "fieldtype": "Currency"},
    {"fieldname": "warranty_expiry", "label": "Warranty Expiry", "fieldtype": "Date"},
    
    {"fieldname": "section_assignment", "label": "Assignment", "fieldtype": "Section Break"},
    {"fieldname": "status", "label": "Status", "fieldtype": "Select", "options": "Available\nAssigned\nUnder Maintenance\nDamaged\nRetired", "default": "Available", "in_list_view": 1},
    {"fieldname": "assigned_to_dog", "label": "Assigned to Dog", "fieldtype": "Link", "options": "K9 Dog"},
    {"fieldname": "assigned_date", "label": "Assigned Date", "fieldtype": "Date"},
    {"fieldname": "current_location", "label": "Current Location", "fieldtype": "Data"},
    
    {"fieldname": "section_maintenance", "label": "Maintenance", "fieldtype": "Section Break"},
    {"fieldname": "last_maintenance_date", "label": "Last Maintenance Date", "fieldtype": "Date"},
    {"fieldname": "next_maintenance_date", "label": "Next Maintenance Date", "fieldtype": "Date"},
    
    {"fieldname": "notes", "label": "Notes", "fieldtype": "Text Editor"}
  ]
}
```

### Step 6.2: Create K9 Food Management DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Food Inventory",
  "module": "K9 Inventory",
  "autoname": "field:food_item",
  "fields": [
    {"fieldname": "food_item", "label": "Food Item", "fieldtype": "Link", "options": "Item", "reqd": 1, "in_list_view": 1},
    {"fieldname": "food_type", "label": "Food Type", "fieldtype": "Link", "options": "K9 Diet Type", "reqd": 1},
    {"fieldname": "current_stock", "label": "Current Stock (kg)", "fieldtype": "Float", "read_only": 1, "in_list_view": 1},
    
    {"fieldname": "section_consumption", "label": "Consumption Planning", "fieldtype": "Section Break"},
    {"fieldname": "total_daily_requirement", "label": "Total Daily Requirement (kg)", "fieldtype": "Float", "read_only": 1},
    {"fieldname": "estimated_days_remaining", "label": "Estimated Days Remaining", "fieldtype": "Float", "read_only": 1},
    
    {"fieldname": "section_thresholds", "label": "Thresholds", "fieldtype": "Section Break"},
    {"fieldname": "reorder_level", "label": "Reorder Level (kg)", "fieldtype": "Float", "reqd": 1},
    {"fieldname": "minimum_stock_level", "label": "Minimum Stock Level (kg)", "fieldtype": "Float", "reqd": 1},
    {"fieldname": "maximum_stock_level", "label": "Maximum Stock Level (kg)", "fieldtype": "Float"},
    
    {"fieldname": "section_supplier", "label": "Supplier Information", "fieldtype": "Section Break"},
    {"fieldname": "preferred_supplier", "label": "Preferred Supplier", "fieldtype": "Link", "options": "Supplier"},
    {"fieldname": "lead_time_days", "label": "Lead Time (Days)", "fieldtype": "Int"},
    {"fieldname": "last_purchase_rate", "label": "Last Purchase Rate", "fieldtype": "Currency"},
    
    {"fieldname": "notes", "label": "Notes", "fieldtype": "Text Editor"}
  ]
}
```

### Step 6.3: Create K9 Food Consumption Log DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Food Consumption Log",
  "module": "K9 Inventory",
  "autoname": "naming_series:",
  "fields": [
    {"fieldname": "naming_series", "label": "Series", "fieldtype": "Select", "options": "K9-FOOD-.YYYY.-", "default": "K9-FOOD-.YYYY.-"},
    {"fieldname": "date", "label": "Date", "fieldtype": "Date", "reqd": 1, "default": "Today", "in_list_view": 1},
    {"fieldname": "consumption_items", "label": "Consumption Items", "fieldtype": "Table", "options": "K9 Food Consumption Item"},
    {"fieldname": "logged_by", "label": "Logged By", "fieldtype": "Link", "options": "User"},
    {"fieldname": "notes", "label": "Notes", "fieldtype": "Small Text"}
  ]
}
```

---

## Phase 7: HRMS Integration - Staff Management

### Step 7.1: Create K9 Staff Shift Assignment DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Staff Shift Assignment",
  "module": "K9 Management",
  "autoname": "naming_series:",
  "fields": [
    {"fieldname": "naming_series", "label": "Series", "fieldtype": "Select", "options": "K9-SHIFT-.YYYY.-", "default": "K9-SHIFT-.YYYY.-"},
    {"fieldname": "employee", "label": "Employee", "fieldtype": "Link", "options": "Employee", "reqd": 1, "in_list_view": 1},
    {"fieldname": "employee_name", "label": "Employee Name", "fieldtype": "Data", "fetch_from": "employee.employee_name", "read_only": 1},
    
    {"fieldname": "section_shift", "label": "Shift Details", "fieldtype": "Section Break"},
    {"fieldname": "shift_type", "label": "Shift Type", "fieldtype": "Link", "options": "Shift Type", "reqd": 1, "in_list_view": 1},
    {"fieldname": "from_date", "label": "From Date", "fieldtype": "Date", "reqd": 1, "in_list_view": 1},
    {"fieldname": "to_date", "label": "To Date", "fieldtype": "Date", "reqd": 1, "in_list_view": 1},
    
    {"fieldname": "section_assignment", "label": "Assignment", "fieldtype": "Section Break"},
    {"fieldname": "assignment", "label": "Assignment", "fieldtype": "Link", "options": "K9 Assignment"},
    {"fieldname": "assigned_location", "label": "Assigned Location", "fieldtype": "Data"},
    {"fieldname": "gps_location", "label": "GPS Location", "fieldtype": "Geolocation"},
    
    {"fieldname": "section_dogs", "label": "Dogs Assigned", "fieldtype": "Section Break"},
    {"fieldname": "dogs_assigned", "label": "Dogs Assigned", "fieldtype": "Table", "options": "K9 Staff Shift Dog"},
    
    {"fieldname": "status", "label": "Status", "fieldtype": "Select", "options": "Scheduled\nActive\nCompleted\nCancelled", "default": "Scheduled"},
    {"fieldname": "notes", "label": "Notes", "fieldtype": "Text Editor"}
  ]
}
```

### Step 7.2: Create K9 Incident Report DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Incident Report",
  "module": "K9 Management",
  "autoname": "naming_series:",
  "isSubmittable": true,
  "fields": [
    {"fieldname": "naming_series", "label": "Series", "fieldtype": "Select", "options": "K9-INC-.YYYY.-", "default": "K9-INC-.YYYY.-"},
    {"fieldname": "incident_date", "label": "Incident Date", "fieldtype": "Datetime", "reqd": 1, "in_list_view": 1},
    {"fieldname": "incident_type", "label": "Incident Type", "fieldtype": "Select", "options": "Security Breach\nDog Injury\nHandler Injury\nEquipment Damage\nClient Complaint\nTraining Accident\nVehicle Incident\nOther", "reqd": 1, "in_list_view": 1},
    {"fieldname": "severity", "label": "Severity", "fieldtype": "Select", "options": "Low\nMedium\nHigh\nCritical", "reqd": 1, "in_list_view": 1},
    
    {"fieldname": "section_location", "label": "Location", "fieldtype": "Section Break"},
    {"fieldname": "assignment", "label": "Assignment", "fieldtype": "Link", "options": "K9 Assignment"},
    {"fieldname": "location", "label": "Location", "fieldtype": "Data"},
    {"fieldname": "gps_location", "label": "GPS Location", "fieldtype": "Geolocation"},
    
    {"fieldname": "section_involved", "label": "Involved Parties", "fieldtype": "Section Break"},
    {"fieldname": "dogs_involved", "label": "Dogs Involved", "fieldtype": "Table", "options": "K9 Incident Dog"},
    {"fieldname": "staff_involved", "label": "Staff Involved", "fieldtype": "Table", "options": "K9 Incident Staff"},
    
    {"fieldname": "section_details", "label": "Incident Details", "fieldtype": "Section Break"},
    {"fieldname": "description", "label": "Description", "fieldtype": "Text Editor", "reqd": 1},
    {"fieldname": "immediate_action_taken", "label": "Immediate Action Taken", "fieldtype": "Text Editor"},
    {"fieldname": "reported_by", "label": "Reported By", "fieldtype": "Link", "options": "Employee", "reqd": 1},
    
    {"fieldname": "section_investigation", "label": "Investigation", "fieldtype": "Section Break"},
    {"fieldname": "investigated_by", "label": "Investigated By", "fieldtype": "Link", "options": "Employee"},
    {"fieldname": "investigation_findings", "label": "Investigation Findings", "fieldtype": "Text Editor"},
    {"fieldname": "root_cause", "label": "Root Cause", "fieldtype": "Text Editor"},
    {"fieldname": "preventive_measures", "label": "Preventive Measures", "fieldtype": "Text Editor"},
    
    {"fieldname": "section_status", "label": "Status", "fieldtype": "Section Break"},
    {"fieldname": "status", "label": "Status", "fieldtype": "Select", "options": "Reported\nUnder Investigation\nResolved\nClosed", "default": "Reported", "in_list_view": 1},
    {"fieldname": "resolution_date", "label": "Resolution Date", "fieldtype": "Date"},
    
    {"fieldname": "attachments", "label": "Attachments", "fieldtype": "Table", "options": "K9 Incident Attachment"}
  ]
}
```

### Step 7.3: Create K9 Staff Training DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Staff Training",
  "module": "K9 Training",
  "autoname": "naming_series:",
  "fields": [
    {"fieldname": "naming_series", "label": "Series", "fieldtype": "Select", "options": "K9-STF-TRN-.YYYY.-", "default": "K9-STF-TRN-.YYYY.-"},
    {"fieldname": "training_program", "label": "Training Program", "fieldtype": "Data", "reqd": 1, "in_list_view": 1},
    {"fieldname": "training_type", "label": "Training Type", "fieldtype": "Select", "options": "Handler Training\nFirst Aid\nK9 Behavior\nSecurity Protocols\nEquipment Handling\nEmergency Response\nOther", "reqd": 1},
    
    {"fieldname": "section_schedule", "label": "Schedule", "fieldtype": "Section Break"},
    {"fieldname": "from_date", "label": "From Date", "fieldtype": "Date", "reqd": 1, "in_list_view": 1},
    {"fieldname": "to_date", "label": "To Date", "fieldtype": "Date", "reqd": 1, "in_list_view": 1},
    {"fieldname": "duration_hours", "label": "Duration (Hours)", "fieldtype": "Float"},
    {"fieldname": "venue", "label": "Venue", "fieldtype": "Data"},
    
    {"fieldname": "section_participants", "label": "Participants", "fieldtype": "Section Break"},
    {"fieldname": "participants", "label": "Participants", "fieldtype": "Table", "options": "K9 Staff Training Participant"},
    
    {"fieldname": "section_trainer", "label": "Trainer", "fieldtype": "Section Break"},
    {"fieldname": "trainer", "label": "Trainer", "fieldtype": "Link", "options": "Employee"},
    {"fieldname": "external_trainer", "label": "External Trainer", "fieldtype": "Data"},
    
    {"fieldname": "status", "label": "Status", "fieldtype": "Select", "options": "Scheduled\nIn Progress\nCompleted\nCancelled", "default": "Scheduled", "in_list_view": 1},
    {"fieldname": "description", "label": "Description", "fieldtype": "Text Editor"}
  ]
}
```

---

## Phase 8: Budgeting Module

### Step 8.1: Create K9 Budget DocType
```javascript
{
  "appName": "k9_security",
  "doctypeName": "K9 Budget",
  "module": "K9 Management",
  "autoname": "naming_series:",
  "isSubmittable": true,
  "fields": [
    {"fieldname": "naming_series", "label": "Series", "fieldtype": "Select", "options": "K9-BDG-.YYYY.-", "default": "K9-BDG-.YYYY.-"},
    {"fieldname": "fiscal_year", "label": "Fiscal Year", "fieldtype": "Link", "options": "Fiscal Year", "reqd": 1, "in_list_view": 1},
    {"fieldname": "budget_period", "label": "Budget Period", "fieldtype": "Select", "options": "Annual\nQuarterly\nMonthly", "reqd": 1},
    {"fieldname": "from_date", "label": "From Date", "fieldtype": "Date", "reqd": 1, "in_list_view": 1},
    {"fieldname": "to_date", "label": "To Date", "fieldtype": "Date", "reqd": 1, "in_list_view": 1},
    
    {"fieldname": "section_categories", "label": "Budget Categories", "fieldtype": "Section Break"},
    {"fieldname": "budget_items", "label": "Budget Items", "fieldtype": "Table", "options": "K9 Budget Item"},
    
    {"fieldname": "section_summary", "label": "Summary", "fieldtype": "Section Break"},
    {"fieldname": "total_budgeted_amount", "label": "Total Budgeted Amount", "fieldtype": "Currency", "read_only": 1, "in_list_view": 1},
    {"fieldname": "total_actual_amount", "label": "Total Actual Amount", "fieldtype": "Currency", "read_only": 1},
    {"fieldname": "variance", "label": "Variance", "fieldtype": "Currency", "read_only": 1},
    {"fieldname": "variance_percentage", "label": "Variance %", "fieldtype": "Percent", "read_only": 1},
    
    {"fieldname": "status", "label": "Status", "fieldtype": "Select", "options": "Draft\nActive\nCompleted", "default": "Draft"},
    {"fieldname": "notes", "label": "Notes", "fieldtype": "Text Editor"}
  ]
}
```

---

## Phase 9: Reporting Framework

### Step 9.1: Create Report Templates
```javascript
// Use frappe_dev:create_report_builder for each report type

// Dog Performance Report
{
  "reportName": "K9DogPerformanceReport",
  "doctype": "K9 Dog",
  "defaultColumns": ["dog_name", "tag_number", "breed", "specialization", "training_level", "status"],
  "availableFilters": [
    {"fieldname": "status", "label": "Status", "fieldtype": "Select"},
    {"fieldname": "breed", "label": "Breed", "fieldtype": "Link"},
    {"fieldname": "training_level", "label": "Training Level", "fieldtype": "Select"}
  ],
  "aggregations": ["count", "group"],
  "exportFormats": ["pdf", "excel", "csv"]
}

// Site Assignment Report
{
  "reportName": "K9SiteAssignmentReport",
  "doctype": "K9 Assignment",
  "defaultColumns": ["title", "customer", "site_name", "start_date", "end_date", "status", "contract_value"],
  "availableFilters": [
    {"fieldname": "customer", "label": "Customer", "fieldtype": "Link"},
    {"fieldname": "status", "label": "Status", "fieldtype": "Select"},
    {"fieldname": "start_date", "label": "Start Date", "fieldtype": "Date"}
  ],
  "aggregations": ["sum", "count", "group"],
  "exportFormats": ["pdf", "excel", "csv"]
}

// Fleet Management Report
{
  "reportName": "K9FleetManagementReport",
  "doctype": "K9 Fleet Vehicle",
  "defaultColumns": ["vehicle_number", "vehicle_type", "status", "current_mileage", "last_service_date", "next_service_date"],
  "availableFilters": [
    {"fieldname": "status", "label": "Status", "fieldtype": "Select"},
    {"fieldname": "vehicle_type", "label": "Vehicle Type", "fieldtype": "Select"}
  ],
  "aggregations": ["count", "group"],
  "exportFormats": ["pdf", "excel", "csv"]
}

// Equipment Inventory Report
{
  "reportName": "K9EquipmentInventoryReport",
  "doctype": "K9 Equipment",
  "defaultColumns": ["equipment_code", "equipment_name", "equipment_type", "status", "assigned_to_dog", "purchase_cost"],
  "availableFilters": [
    {"fieldname": "status", "label": "Status", "fieldtype": "Select"},
    {"fieldname": "equipment_type", "label": "Equipment Type", "fieldtype": "Select"}
  ],
  "aggregations": ["count", "sum", "group"],
  "exportFormats": ["pdf", "excel", "csv"]
}
```

### Step 9.2: Create Dashboard Components
```javascript
// Use frappe_dev:create_chart_dashboard

{
  "dashboardName": "K9ManagementDashboard",
  "layout": "grid",
  "exportable": true,
  "filters": ["from_date", "to_date", "status"],
  "charts": [
    {
      "name": "dogs_by_status",
      "type": "pie",
      "title": "Dogs by Status",
      "dataSource": "K9 Dog",
      "refreshInterval": 300
    },
    {
      "name": "assignments_trend",
      "type": "line",
      "title": "Assignments Trend",
      "dataSource": "K9 Assignment",
      "refreshInterval": 300
    },
    {
      "name": "fleet_utilization",
      "type": "bar",
      "title": "Fleet Utilization",
      "dataSource": "K9 Fleet Trip",
      "refreshInterval": 300
    },
    {
      "name": "training_completion",
      "type": "gauge",
      "title": "Training Completion Rate",
      "dataSource": "K9 Training Test",
      "refreshInterval": 300
    },
    {
      "name": "budget_variance",
      "type": "bar",
      "title": "Budget vs Actual",
      "dataSource": "K9 Budget",
      "refreshInterval": 300
    },
    {
      "name": "food_inventory",
      "type": "gauge",
      "title": "Food Inventory Level",
      "dataSource": "K9 Food Inventory",
      "refreshInterval": 300
    }
  ]
}
```

---

## Phase 10: Vue.js Frontend Development

### Step 10.1: Create Main Application Layout
```javascript
// Use frappe_dev:create_app_layout

{
  "layoutName": "K9SecurityLayout",
  "layoutType": "sidebar-left",
  "colorScheme": "user-preference",
  "features": [
    "collapsible-sidebar",
    "sticky-header",
    "breadcrumbs",
    "notifications",
    "user-menu",
    "global-search",
    "theme-toggle",
    "mobile-responsive"
  ],
  "sidebarItems": [
    {
      "label": "Dashboard",
      "to": "/k9-dashboard",
      "icon": "home"
    },
    {
      "label": "K9 Management",
      "icon": "dog",
      "children": [
        {"label": "Dogs", "to": "/k9-dogs"},
        {"label": "Health Records", "to": "/k9-health-records"},
        {"label": "Vet Appointments", "to": "/k9-vet-appointments"},
        {"label": "Weight Tracking", "to": "/k9-weight-logs"}
      ]
    },
    {
      "label": "Training",
      "icon": "award",
      "children": [
        {"label": "Training Schedules", "to": "/k9-training-schedules"},
        {"label": "Training Tests", "to": "/k9-training-tests"},
        {"label": "Staff Training", "to": "/k9-staff-training"}
      ]
    },
    {
      "label": "Assignments",
      "icon": "briefcase",
      "children": [
        {"label": "Active Assignments", "to": "/k9-assignments"},
        {"label": "Customer Analytics", "to": "/k9-customer-analytics"}
      ]
    },
    {
      "label": "Fleet Management",
      "icon": "truck",
      "children": [
        {"label": "Vehicles", "to": "/k9-fleet-vehicles"},
        {"label": "Trips", "to": "/k9-fleet-trips"},
        {"label": "Maintenance", "to": "/k9-fleet-maintenance"},
        {"label": "Fuel Logs", "to": "/k9-fuel-logs"}
      ]
    },
    {
      "label": "Inventory",
      "icon": "package",
      "children": [
        {"label": "Equipment", "to": "/k9-equipment"},
        {"label": "Food Inventory", "to": "/k9-food-inventory"}
      ]
    },
    {
      "label": "Staff Management",
      "icon": "users",
      "children": [
        {"label": "Shift Assignments", "to": "/k9-staff-shifts"},
        {"label": "Incident Reports", "to": "/k9-incidents"}
      ]
    },
    {
      "label": "Reports",
      "icon": "bar-chart",
      "children": [
        {"label": "Dog Performance", "to": "/reports/k9-dog-performance"},
        {"label": "Site Reports", "to": "/reports/k9-site-assignments"},
        {"label": "Fleet Reports", "to": "/reports/k9-fleet-management"},
        {"label": "Budget Reports", "to": "/reports/k9-budget-analysis"}
      ]
    },
    {
      "label": "Budgeting",
      "icon": "dollar-sign",
      "to": "/k9-budgets"
    },
    {
      "label": "Settings",
      "icon": "settings",
      "to": "/k9-settings"
    }
  ]
}
```

### Step 10.2: Create List Views for Major DocTypes
```javascript
// Generate list views for each major DocType
// Example for K9 Dog:

// Use frappe_dev:generate_list_view
{
  "doctype": "K9 Dog",
  "columns": [
    {"label": "Dog Name", "key": "dog_name", "width": "200px"},
    {"label": "Tag Number", "key": "tag_number", "width": "150px"},
    {"label": "Breed", "key": "breed", "width": "150px"},
    {"label": "Status", "key": "status", "width": "120px"},
    {"label": "Current Handler", "key": "current_handler", "width": "180px"},
    {"label": "Age", "key": "age", "width": "80px"}
  ],
  "filters": ["status", "breed", "current_handler", "specialization"],
  "actions": [
    {
      "label": "View Profile",
      "action": "router.push(`/k9-dog/${row.name}`)"
    },
    {
      "label": "Schedule Vet Appointment",
      "action": "openVetAppointmentDialog(row)"
    },
    {
      "label": "Log Weight",
      "action": "openWeightLogDialog(row)"
    }
  ]
}

// Repeat for other major DocTypes:
// - K9 Assignment
// - K9 Fleet Vehicle
// - K9 Training Schedule
// - K9 Health Record
// - K9 Equipment
```

### Step 10.3: Create Form Views
```javascript
// Use frappe_dev:generate_form_view for major DocTypes

{
  "doctype": "K9 Dog",
  "layout": "sections",
  "includeValidation": true,
  "fields": [] // All fields from DocType, organized by sections
}

// Repeat for other major DocTypes
```

### Step 10.4: Create Specialized Components

#### Dog Profile Component
```javascript
// Use frappe_dev:create_vue_component

{
  "componentName": "K9DogProfile",
  "componentType": "page",
  "outputPath": "k9_security/k9_security/public/js/components/K9DogProfile.vue",
  "props": [
    {"name": "dogId", "type": "String", "required": true}
  ],
  "frappeUIComponents": ["Card", "Badge", "Button", "Tabs"],
  "template": `
    <div class="k9-dog-profile">
      <!-- Dog header with photo, name, tag, status -->
      <!-- Tabs for: Overview, Health, Training, Assignments, Performance -->
      <!-- Quick actions: Schedule Vet, Log Weight, Assign Handler -->
    </div>
  `,
  "script": `
    // Fetch dog data
    // Load related records (health, training, assignments)
    // Implement quick actions
  `
}
```

#### Customer 360 Analytics Component
```javascript
{
  "componentName": "K9CustomerAnalytics",
  "componentType": "page",
  "outputPath": "k9_security/k9_security/public/js/components/K9CustomerAnalytics.vue",
  "props": [
    {"name": "customerId", "type": "String", "required": true}
  ],
  "frappeUIComponents": ["Card", "Tabs"],
  "template": `
    <div class="k9-customer-analytics">
      <!-- Customer overview -->
      <!-- Active assignments map -->
      <!-- Revenue analytics -->
      <!-- Service history -->
      <!-- Performance metrics -->
    </div>
  `
}
```

#### Fleet Dashboard Component
```javascript
{
  "componentName": "K9FleetDashboard",
  "componentType": "page",
  "outputPath": "k9_security/k9_security/public/js/components/K9FleetDashboard.vue",
  "frappeUIComponents": ["Card"],
  "template": `
    <div class="k9-fleet-dashboard">
      <!-- Vehicle status overview -->
      <!-- Maintenance alerts -->
      <!-- Fuel consumption charts -->
      <!-- Active trips map -->
    </div>
  `
}
```

### Step 10.5: Create Vue Router Configuration
```javascript
// Use frappe_dev:create_vue_router

{
  "baseUrl": "/k9",
  "includeAuthGuard": true,
  "includeProgressBar": true,
  "scrollBehavior": "smooth",
  "routes": [
    {
      "path": "/dashboard",
      "name": "K9Dashboard",
      "component": "@/pages/K9Dashboard.vue",
      "meta": {"title": "K9 Dashboard", "requiresAuth": true}
    },
    {
      "path": "/dogs",
      "name": "K9DogList",
      "component": "@/pages/K9DogList.vue",
      "meta": {"title": "Dogs", "requiresAuth": true}
    },
    {
      "path": "/dog/:id",
      "name": "K9DogProfile",
      "component": "@/pages/K9DogProfile.vue",
      "meta": {"title": "Dog Profile", "requiresAuth": true}
    }
    // Add routes for all major views
  ]
}
```

### Step 10.6: Create Pinia Stores
```javascript
// Use frappe_dev:create_pinia_store

// Dog Store
{
  "storeName": "k9Dog",
  "storeType": "setup",
  "doctype": "K9 Dog",
  "persistState": true,
  "cacheTimeout": 300,
  "state": [
    {"name": "dogs", "type": "array", "default": "[]"},
    {"name": "currentDog", "type": "object", "default": "null"},
    {"name": "loading", "type": "boolean", "default": "false"}
  ],
  "getters": ["activeDogs", "retiredDogs", "dogsInTraining"],
  "actions": [
    {"name": "fetchDogs", "async": true},
    {"name": "fetchDogById", "async": true},
    {"name": "createDog", "async": true},
    {"name": "updateDog", "async": true}
  ]
}

// Assignment Store
{
  "storeName": "k9Assignment",
  "storeType": "setup",
  "doctype": "K9 Assignment",
  "persistState": false,
  "state": [
    {"name": "assignments", "type": "array", "default": "[]"},
    {"name": "activeAssignments", "type": "array", "default": "[]"}
  ],
  "actions": [
    {"name": "fetchAssignments", "async": true},
    {"name": "createAssignment", "async": true},
    {"name": "updateAssignment", "async": true}
  ]
}

// Fleet Store
{
  "storeName": "k9Fleet",
  "storeType": "setup",
  "doctype": "K9 Fleet Vehicle",
  "state": [
    {"name": "vehicles", "type": "array", "default": "[]"},
    {"name": "activeTrips", "type": "array", "default": "[]"}
  ],
  "actions": [
    {"name": "fetchVehicles", "async": true},
    {"name": "logTrip", "async": true},
    {"name": "scheduleMaintenanceance", "async": true}
  ]
}
```

---

## Phase 11: Automation & Workflows

### Step 11.1: Create Server Scripts for Automation
```javascript
// Use frappe_dev:create_api_endpoint

// Auto-calculate dog age
{
  "appName": "k9_security",
  "module": "K9 Management",
  "fileName": "k9_dog_age_calculator",
  "functionName": "calculate_dog_age",
  "code": `
def calculate_dog_age(doc, method):
    if doc.date_of_birth:
        from datetime import date
        today = date.today()
        dob = doc.date_of_birth
        age = (today - dob).days / 365.25
        doc.age = round(age, 1)
`,
  "allowGuest": false
}

// Auto-trigger food purchase when below reorder level
{
  "appName": "k9_security",
  "module": "K9 Inventory",
  "fileName": "k9_food_reorder_alert",
  "functionName": "check_food_reorder",
  "code": `
def check_food_reorder(doc, method):
    if doc.current_stock <= doc.reorder_level:
        # Create Purchase Request
        frappe.get_doc({
            "doctype": "Material Request",
            "material_request_type": "Purchase",
            "items": [{
                "item_code": doc.food_item,
                "qty": doc.maximum_stock_level - doc.current_stock,
                "schedule_date": frappe.utils.add_days(None, doc.lead_time_days or 7)
            }]
        }).insert()
        
        # Send notification
        frappe.sendmail(
            recipients=["procurement@company.com"],
            subject=f"K9 Food Reorder Alert: {doc.food_item}",
            message=f"Stock level for {doc.food_item} is below reorder point."
        )
`,
  "allowGuest": false
}

// Auto-create vet appointment reminders
{
  "appName": "k9_security",
  "module": "K9 Management",
  "fileName": "k9_vet_reminder",
  "functionName": "send_vet_reminders",
  "code": `
def send_vet_reminders():
    from frappe.utils import add_days, today
    
    # Get appointments in next 3 days
    appointments = frappe.get_all(
        "K9 Vet Appointment",
        filters={
            "status": "Scheduled",
            "appointment_date": ["between", [today(), add_days(today(), 3)]]
        },
        fields=["name", "dog", "dog_name", "appointment_date", "veterinarian"]
    )
    
    for apt in appointments:
        dog = frappe.get_doc("K9 Dog", apt.dog)
        if dog.current_handler:
            handler = frappe.get_doc("Employee", dog.current_handler)
            # Send email reminder
            frappe.sendmail(
                recipients=[handler.user_id],
                subject=f"Vet Appointment Reminder: {apt.dog_name}",
                message=f"Reminder: {apt.dog_name} has a vet appointment on {apt.appointment_date}"
            )
`,
  "allowGuest": false
}
```

### Step 11.2: Add Scheduled Jobs
```javascript
// Use frappe_dev:add_hook

{
  "appName": "k9_security",
  "hookType": "scheduler_events",
  "hookConfig": {
    "daily": [
      "k9_security.k9_management.doctype.k9_dog.k9_dog.update_all_dog_ages",
      "k9_security.k9_inventory.doctype.k9_food_inventory.k9_food_inventory.check_food_levels",
      "k9_security.k9_management.doctype.k9_vet_appointment.k9_vet_appointment.send_vet_reminders"
    ],
    "weekly": [
      "k9_security.k9_fleet_management.doctype.k9_fleet_vehicle.k9_fleet_vehicle.check_maintenance_due"
    ]
  }
}
```

### Step 11.3: Create Workflow for Assignment Approval
```javascript
// Use frappe_dev:add_hook

{
  "appName": "k9_security",
  "hookType": "doc_events",
  "hookConfig": {
    "K9 Assignment": {
      "on_submit": "k9_security.k9_crm.doctype.k9_assignment.k9_assignment.on_assignment_submit",
      "on_cancel": "k9_security.k9_crm.doctype.k9_assignment.k9_assignment.on_assignment_cancel"
    },
    "K9 Dog": {
      "validate": "k9_security.k9_management.doctype.k9_dog.k9_dog.calculate_dog_age",
      "on_update": "k9_security.k9_management.doctype.k9_dog.k9_dog.update_linked_asset"
    },
    "K9 Fleet Trip": {
      "on_submit": "k9_security.k9_fleet_management.doctype.k9_fleet_trip.k9_fleet_trip.update_vehicle_mileage"
    }
  }
}
```

---

## Phase 12: Integration & Testing

### Step 12.1: ERPNext Integration Tests
```javascript
// Use frappe_dev:create_test

{
  "appName": "k9_security",
  "testType": "integration",
  "targetDoctype": "K9 Assignment",
  "testCases": [
    {
      "name": "test_sales_order_creation",
      "description": "Test automatic Sales Order creation from K9 Assignment"
    },
    {
      "name": "test_customer_linking",
      "description": "Test ERPNext Customer linking"
    },
    {
      "name": "test_asset_integration",
      "description": "Test K9 Dog to Asset linking"
    }
  ]
}
```

### Step 12.2: HRMS Integration Tests
```javascript
{
  "appName": "k9_security",
  "testType": "integration",
  "targetDoctype": "K9 Staff Shift Assignment",
  "testCases": [
    {
      "name": "test_attendance_integration",
      "description": "Test attendance marking with geo-tagging"
    },
    {
      "name": "test_shift_type_linking",
      "description": "Test HRMS Shift Type integration"
    }
  ]
}
```

### Step 12.3: Vue Component Tests
```javascript
// Use frappe_dev:create_vue_component_tests

{
  "componentPath": "k9_security/public/js/components/K9DogProfile.vue",
  "testFramework": "vitest",
  "testTypes": ["unit", "integration"],
  "mockFrappeAPI": true,
  "includeFixtures": true
}
```

---

## Phase 13: Documentation & Deployment

### Step 13.1: Generate User Documentation
```markdown
# K9 Security Management System - User Guide

## Table of Contents
1. Introduction
2. Getting Started
3. K9 Management
   - Dog Registration
   - Health Records
   - Weight Tracking
   - Vet Appointments
4. Training Management
   - Training Schedules
   - Training Tests
   - Staff Training
5. Assignment Management
   - Creating Assignments
   - Customer Analytics
6. Fleet Management
   - Vehicle Management
   - Trip Logging
   - Maintenance Tracking
   - Fuel Management
7. Inventory Management
   - Equipment Tracking
   - Food Inventory
8. Staff Management
   - Shift Assignments
   - Incident Reporting
9. Budgeting
10. Reports & Analytics
```

### Step 13.2: Create Installation Guide
```bash
# Installation Steps

1. Install K9 Security Management System
bench get-app https://github.com/your-org/k9_security
bench --site your-site install-app k9_security

2. Run Initial Setup
bench --site your-site execute k9_security.setup.install.setup_k9_security

3. Configure Settings
- Navigate to K9 Settings
- Configure default values
- Set up email notifications
- Configure GPS settings

4. Import Master Data
- Import K9 Breeds
- Import Specialization Types
- Import Diet Types
- Import Test Types

5. Build Frontend Assets
cd apps/k9_security
npm install
npm run build

6. Restart Bench
bench restart
```

---

## Phase 14: Performance Optimization

### Step 14.1: Database Indexing
```python
# Add indexes to frequently queried fields
{
  "doctype": "K9 Dog",
  "indexes": ["tag_number", "status", "current_handler", "breed"]
}

{
  "doctype": "K9 Assignment",
  "indexes": ["customer", "status", "start_date", "end_date"]
}

{
  "doctype": "K9 Fleet Trip",
  "indexes": ["vehicle", "trip_date", "status"]
}
```

### Step 14.2: Caching Strategy
```javascript
// Implement caching in Pinia stores
{
  "cacheKeys": [
    "k9_active_dogs",
    "k9_active_assignments",
    "k9_fleet_vehicles",
    "k9_dog_breeds"
  ],
  "cacheDuration": 300 // 5 minutes
}
```

---

## Development Checklist

### Phase 1-4: Core Setup ✓
- [ ] Scaffold application
- [ ] Create K9 Dog DocType with all fields
- [ ] Create Health Management DocTypes
- [ ] Create Training DocTypes
- [ ] Create Assignment DocType with ERPNext integration

### Phase 5-6: Fleet & Inventory ✓
- [ ] Create Fleet Management DocTypes
- [ ] Create Equipment Management
- [ ] Create Food Management with auto-reorder

### Phase 7-8: HR & Budgeting ✓
- [ ] Create Staff Management with HRMS integration
- [ ] Create Incident Reporting
- [ ] Create Budgeting Module

### Phase 9: Reporting ✓
- [ ] Create all report templates
- [ ] Create dashboard with charts
- [ ] Test export functionality

### Phase 10: Frontend ✓
- [ ] Create Vue.js layout
- [ ] Create list views for all DocTypes
- [ ] Create form views
- [ ] Create specialized components
- [ ] Set up Vue Router
- [ ] Create Pinia stores

### Phase 11-12: Automation & Testing ✓
- [ ] Create automation scripts
- [ ] Set up scheduled jobs
- [ ] Create workflows
- [ ] Write integration tests
- [ ] Write component tests

### Phase 13-14: Documentation & Optimization ✓
- [ ] Write user documentation
- [ ] Create installation guide
- [ ] Optimize database queries
- [ ] Implement caching

---

## Additional Notes for Development

### MCP Server Usage
Throughout development, use the frappe-dev MCP server tools:
- `frappe_dev:create_doctype` for all DocTypes
- `frappe_dev:create_vue_component` for Vue components
- `frappe_dev:create_pinia_store` for state management
- `frappe_dev:generate_list_view` for list pages
- `frappe_dev:generate_form_view` for form pages
- `frappe_dev:create_api_endpoint` for server-side logic
- `frappe_dev:create_test` for testing

### Best Practices
1. **Naming Conventions**: Use `K9` prefix for all doctypes
2. **ERPNext Integration**: Always link to standard ERPNext doctypes (Customer, Asset, Item, etc.)
3. **HRMS Integration**: Use Employee doctype for all staff references
4. **GPS Fields**: Use Geolocation fieldtype for location tracking
5. **File Uploads**: Use Attach/Attach Image for documents and photos
6. **Currency**: Always use Currency fieldtype for monetary values
7. **Validation**: Add client and server-side validation
8. **Permissions**: Set up role-based permissions for each DocType

### Child Tables Needed
Create these child table DocTypes:
- K9 Specialization
- K9 Handler History
- K9 Medication
- K9 Health Record Attachment
- K9 Training Schedule Dog
- K9 Training Schedule Trainer
- K9 Training Activity
- K9 Test Criteria
- K9 Assignment Dog
- K9 Assignment Handler
- K9 Fleet Trip Dog
- K9 Fleet Trip Handler
- K9 Fleet Maintenance Item
- K9 Food Consumption Item
- K9 Staff Shift Dog
- K9 Incident Dog
- K9 Incident Staff
- K9 Incident Attachment
- K9 Staff Training Participant
- K9 Budget Item

### Master Data DocTypes
Create these master DocTypes:
- K9 Breed
- K9 Specialization Type
- K9 Diet Type
- K9 Training Program
- K9 Test Type

This comprehensive plan should guide the development of your K9 Security Management System using the frappe-dev MCP server tools. The system will be fully integrated with ERPNext and HRMS, feature-rich, and production-ready.