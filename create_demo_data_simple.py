import frappe

@frappe.whitelist()
def create_basic_demo_data():
    """Create basic demo data for K9 Security system"""
    
    frappe.db.begin()
    try:
        print("Creating basic demo data...")
        
        # Create K9 Supplier
        supplier = frappe.new_doc('K9 Supplier')
        supplier.update({
            'supplier_name': 'PetCorp Supplies',
            'supplier_type': 'Food',
            'contact_person': 'John Smith',
            'email': 'john@petcorp.com',
            'phone': '+1-555-0101',
            'address': '123 Pet Supply St, Dog City, DC 12345',
            'pincode': '12345',
            'rating': 4.5,
            'status': 'Active'
        })
        supplier.insert()
        print(f"Created supplier: {supplier.name}")
        
        # Create K9 Training Program
        program = frappe.new_doc('K9 Training Program')
        program.update({
            'program_name': 'Basic Obedience Training',
            'description': 'Fundamental commands and behavior training',
            'duration_weeks': 8,
            'certification_required': 1,
            'status': 'Active'
        })
        program.insert()
        print(f"Created training program: {program.name}")
        
        # Create K9 Dog
        from frappe.utils import add_days, nowdate
        dog = frappe.new_doc('K9 Dog')
        dog.update({
            'dog_name': 'Rex',
            'breed': 'German Shepherd',
            'date_of_birth': add_days(nowdate(), -1095),  # 3 years old
            'gender': 'Male',
            'status': 'Active',
            'handler': 'Officer Johnson',
            'specialization': 'Security Patrol',
            'weight': 35.5,
            'microchip_id': 'MC001REX',
            'registration_number': 'K9-2024-001'
        })
        dog.insert()
        print(f"Created dog: {dog.name}")
        
        # Create K9 Staff
        staff = frappe.new_doc('K9 Staff')
        staff.update({
            'employee_name': 'Officer Johnson',
            'role': 'K9 Handler',
            'department': 'Security',
            'status': 'Active',
            'email': 'johnson@k9security.com',
            'phone': '+1-555-1001',
            'hire_date': add_days(nowdate(), -365),
            'certifications': 'K9 Handler Certification, Security Training Level 2'
        })
        staff.insert()
        print(f"Created staff: {staff.name}")
        
        # Create Customer if not exists
        if not frappe.db.exists('Customer', 'Metro Airport Authority'):
            customer = frappe.new_doc('Customer')
            customer.customer_name = 'Metro Airport Authority'
            customer.insert()
            print(f"Created customer: {customer.name}")
        
        # Create K9 Customer Feedback
        feedback = frappe.new_doc('K9 Customer Feedback')
        feedback.update({
            'customer': 'Metro Airport Authority',
            'feedback_type': 'Service Quality',
            'subject': 'Excellent K9 security services',
            'rating': 5,
            'description': 'Very satisfied with the K9 security services provided.',
            'status': 'Received'
        })
        feedback.insert()
        print(f"Created feedback: {feedback.name}")
        
        # Create K9 Customer Communication
        communication = frappe.new_doc('K9 Customer Communication')
        communication.update({
            'customer': 'Metro Airport Authority',
            'communication_type': 'Email',
            'subject': 'Service update',
            'direction': 'Outbound',
            'message': 'Thank you for choosing our K9 security services.',
            'status': 'Sent'
        })
        communication.insert()
        print(f"Created communication: {communication.name}")
        
        # Create K9 Equipment
        equipment = frappe.new_doc('K9 Equipment')
        equipment.update({
            'item_code': 'EQ-001',
            'type': 'Harness',
            'quantity': 15,
            'unit': 'Each',
            'location': 'Equipment Room A',
            'status': 'Available',
            'valuation_rate': 75.00
        })
        equipment.insert()
        print(f"Created equipment: {equipment.name}")
        
        frappe.db.commit()
        print("Demo data creation completed successfully!")
        return {"success": True, "message": "Demo data created successfully"}
        
    except Exception as e:
        frappe.db.rollback()
        print(f"Error creating demo data: {str(e)}")
        frappe.log_error(str(e), "Demo Data Creation Error")
        return {"success": False, "error": str(e)}