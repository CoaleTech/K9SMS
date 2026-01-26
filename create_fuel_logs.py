#!/usr/bin/env python3
"""Create fuel log demo data"""
import frappe
import random
from frappe.utils import add_days, nowdate

def main():
    # Delete existing
    frappe.db.sql("DELETE FROM `tabK9 Fuel Log`")
    frappe.db.commit()
    print("Deleted existing fuel logs")
    
    # Get vehicles
    vehicles = frappe.get_all('K9 Fleet Vehicle', pluck='name')
    print(f"Found {len(vehicles)} vehicles")
    
    stations = ['Shell Station', 'Total Energies', 'Rubis', 'National Oil', 'Kobil']
    total_logs = 0
    
    for vehicle in vehicles:
        vehicle_doc = frappe.get_doc('K9 Fleet Vehicle', vehicle)
        fuel_type = vehicle_doc.fuel_type or 'Diesel'
        
        num_logs = random.randint(12, 25)
        current_mileage = random.randint(15000, 40000)
        
        for i in range(num_logs):
            fuel_date = add_days(nowdate(), -random.randint(0, 180))
            liters = round(random.uniform(20, 60), 1)
            price_per_liter = random.uniform(175, 195) if fuel_type == 'Diesel' else random.uniform(180, 200)
            cost = round(liters * price_per_liter, 2)
            current_mileage += random.randint(150, 600)
            
            fuel_log = frappe.get_doc({
                'doctype': 'K9 Fuel Log',
                'vehicle': vehicle,
                'date': fuel_date,
                'liters': liters,
                'cost': cost,
                'mileage': current_mileage,
                'fuel_type': fuel_type,
                'fuel_station': f'{random.choice(stations)} #{random.randint(1, 50)}',
                'notes': 'Regular fuel fill-up'
            })
            fuel_log.insert(ignore_permissions=True)
            total_logs += 1
    
    frappe.db.commit()
    print(f"Created {total_logs} fuel logs for {len(vehicles)} vehicles")

if __name__ == "__main__":
    frappe.init(site='k9')
    frappe.connect()
    main()
    frappe.destroy()
