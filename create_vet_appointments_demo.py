#!/usr/bin/env python3
"""
Create demo vet appointments for K9 Security
"""
import frappe
from frappe import _
from frappe.utils import nowdate, getdate, add_days
import random

def create_vet_appointments_demo():
    """Create demo vet appointments"""
    print("Creating demo vet appointments...")

    try:
        # Get existing dogs
        dogs = frappe.get_all('K9 Dog', fields=['name', 'dog_name'])
        if not dogs:
            print("No dogs found. Please create dogs first.")
            return

        veterinarians = [
            'Dr. Sarah Johnson', 'Dr. Michael Chen', 'Dr. Emily Rodriguez',
            'Dr. David Thompson', 'Dr. Lisa Park', 'Dr. Robert Wilson'
        ]
        clinics = [
            'City Animal Hospital', 'Metro Vet Clinic', 'K9 Care Center',
            'Emergency Animal Services', 'Companion Animal Hospital', 'Veterinary Specialists'
        ]
        appointment_types = ['Routine Checkup', 'Vaccination', 'Follow-up', 'Emergency', 'Surgery']
        reasons = [
            'Annual health checkup and vaccinations',
            'Vaccination booster shots',
            'Follow-up on previous treatment',
            'Injury assessment and treatment',
            'Dental cleaning and check',
            'Skin condition evaluation',
            'Weight management consultation',
            'Behavioral health assessment',
            'Pre-travel health certificate',
            'Senior dog wellness exam'
        ]

        appointments_created = 0

        for dog in dogs:
            # Create 2-4 appointments per dog
            num_appointments = random.randint(2, 4)
            for i in range(num_appointments):
                try:
                    # Create appointments over the past year
                    appointment_date = add_days(nowdate(), -random.randint(0, 365))
                    appointment_datetime = f"{appointment_date} {random.randint(9, 16):02d}:{random.randint(0, 3)*15:02d}:00"

                    # Determine status based on date
                    if appointment_date < nowdate():
                        status = random.choice(['Completed', 'Cancelled', 'No Show'])
                    else:
                        status = random.choice(['Scheduled', 'Confirmed'])

                    appointment = frappe.get_doc({
                        'doctype': 'K9 Vet Appointment',
                        'dog': dog.name,
                        'appointment_date': appointment_datetime,
                        'appointment_type': random.choice(appointment_types),
                        'veterinarian': random.choice(veterinarians),
                        'clinic': random.choice(clinics),
                        'clinic_contact': f'+1-555-{random.randint(100, 999)}-{random.randint(1000, 9999)}',
                        'clinic_address': f'{random.randint(100, 999)} Main Street, City, State {random.randint(10000, 99999)}',
                        'reason': random.choice(reasons),
                        'status': status,
                        'notes': f'Appointment #{i+1} for {dog.dog_name}'
                    })
                    appointment.insert()
                    appointments_created += 1
                    print(f"Created vet appointment for {dog.dog_name} on {appointment_date}")
                except Exception as e:
                    print(f"Skipping vet appointment for {dog.dog_name}: {e}")

        frappe.db.commit()
        print(f"✅ Created {appointments_created} vet appointments successfully!")
        return {'success': True, 'appointments_created': appointments_created}

    except Exception as e:
        frappe.log_error(str(e), "Vet Appointments Demo Data")
        frappe.db.rollback()
        print(f"❌ Failed to create vet appointments: {str(e)}")
        return {'success': False, 'error': str(e)}

if __name__ == "__main__":
    create_vet_appointments_demo()