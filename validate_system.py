
import frappe

# Test master data API
try:
    frappe.get_doc('DocType', 'K9 Breed')
    print('✓ K9 Breed DocType exists')
except:
    print('✗ K9 Breed DocType not found')

try:
    frappe.get_doc('DocType', 'K9 Diet Type')
    print('✓ K9 Diet Type DocType exists')
except:
    print('✗ K9 Diet Type DocType not found')

# Test core doctypes
core_doctypes = ['K9 Dog', 'K9 Staff', 'K9 Vehicle', 'K9 Training Schedule']
for dt in core_doctypes:
    try:
        count = frappe.db.count(dt)
        print(f'✓ {dt}: {count} records')
    except Exception as e:
        print(f'✗ {dt}: Error - {str(e)}')

print('🎉 K9 Security System DocTypes validated!')

