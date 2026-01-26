#!/usr/bin/env python3
"""
Simple Demo Data Creation for K9 Security System
"""

import frappe
from frappe.utils import nowdate, add_days

def create_simple_demo_data():
    """Create minimal demo data for testing"""
    
    print("Creating simple demo data...")
    
    try:
        # Create a simple dog with correct date
        dog_data = {
            'dog_name': 'Max',
            'breed': 'German Shepherd',
            'date_of_birth': add_days(nowdate(), -1095),  # 3 years old
            'gender': 'Male',
            'status': 'Active',
            'handler': 'Officer Johnson',
            'specialization': 'Security',
            'weight': 35.0,
            'tag_number': 'K9-MAX-001',
            'microchip_id': 'MC001MAX',
            'registration_number': 'REG001'
        }
        
        dog = frappe.new_doc('K9 Dog')
        dog.update(dog_data)
        dog.insert()
        print(f"Created dog: {dog.name}")
        
        # Create weight log
        weight_log = frappe.new_doc('K9 Weight Log')
        weight_log.update({
            'dog': dog.name,
            'weight': 35.0,
            'date': nowdate(),
            'recorded_by': frappe.session.user,
            'notes': 'Initial weight record'
        })
        weight_log.insert()
        print(f"Created weight log: {weight_log.name}")
        
        # Create equipment
        equipment = frappe.new_doc('K9 Equipment')
        equipment.update({
            'name': 'Training Harness #1',
            'item_code': 'ITM-HARNESS-001',
            'type': 'Training',
            'quantity': 1,
            'location': 'Stores - K9',
            'status': 'Available',
            'valuation_rate': 75.00
        })
        equipment.insert()
        print(f"Created equipment: {equipment.name}")
        
        frappe.db.commit()
        print("Simple demo data created successfully!")
        return True
        
    except Exception as e:
        frappe.db.rollback()
        print(f"Error creating demo data: {str(e)}")
        return False

if __name__ == "__main__":
    create_simple_demo_data()