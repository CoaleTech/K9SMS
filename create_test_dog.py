#!/usr/bin/env python3

import frappe

def create_test_dog():
    """Create a test K9 Dog record"""
    try:
        # Check if test dog already exists
        existing = frappe.get_all('K9 Dog', filters={'tag_number': 'TEST-001'})
        if existing:
            print("Test dog already exists")
            return

        # Create test dog
        dog = frappe.get_doc({
            'doctype': 'K9 Dog',
            'dog_name': 'Max',
            'tag_number': 'TEST-001',
            'breed': 'German Shepherd',  # This should be a Link field, but for testing we'll use a string
            'age': 3,
            'status': 'Active',
            'current_handler': 'Test Handler'
        })
        dog.insert()
        frappe.db.commit()
        print("Test dog created successfully")

    except Exception as e:
        print(f"Error creating test dog: {e}")
        frappe.db.rollback()

if __name__ == "__main__":
    create_test_dog()