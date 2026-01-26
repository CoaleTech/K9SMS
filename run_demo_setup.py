#!/usr/bin/env python3
"""
Script to run K9 Security demo data setup
"""
import sys
import os

# Add the apps directory to Python path
sys.path.insert(0, '/Users/mac/ERPNext/K9SMS/apps')

# Set up Frappe environment
os.environ['FRAPPE_SITE'] = 'k9'

import frappe
from frappe.utils import cstr

def run_demo_setup():
    """Run the demo data setup"""
    try:
        # Initialize Frappe
        frappe.init(site='k9')
        frappe.connect()

        # Import the demo_data module directly
        sys.path.insert(0, '/Users/mac/ERPNext/K9SMS/apps/k9_security')
        import k9_security.demo_data as demo_module

        print("Starting K9 Security demo data setup...")
        result = demo_module.setup_demo_data()

        if result and result.get('success'):
            print("✅ Demo data setup completed successfully!")
            print(f"Message: {result.get('message', 'No message')}")
        else:
            print("❌ Demo data setup failed!")
            print(f"Error: {result.get('error', 'Unknown error') if result else 'No result returned'}")

        frappe.db.commit()

    except Exception as e:
        print(f"❌ Error running demo data setup: {str(e)}")
        import traceback
        traceback.print_exc()
        frappe.db.rollback()

    finally:
        frappe.destroy()

if __name__ == "__main__":
    run_demo_setup()