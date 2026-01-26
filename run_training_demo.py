#!/usr/bin/env python3
import frappe
from k9_security.demo_data import K9SecurityDemoData

def run_training_demo():
    d = K9SecurityDemoData()
    d.create_training_programs_and_schedules()
    print("Training demo data created successfully")

if __name__ == "__main__":
    run_training_demo()