import os
import django

# Set the Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'SendToDB.settings')

# Setup Django
django.setup()

from app.models import Student

# Sample data to insert
students_data = [
    {
        'firstname': 'Ram',
        'lastname': 'Sharma',
        'number': 1234567890,
        'password': 'password1',
        'email': 'ram@example.com',
        'address': 'Kathmandu',
        'city': 'Kathmandu',
        'state': 'Bagmati',
        'zip_code': '44600'
    },
    {
        'firstname': 'Sita',
        'lastname': 'Thapa',
        'number': 9876543210,
        'password': 'password2',
        'email': 'sita@example.com',
        'address': 'Pokhara',
        'city': 'Pokhara',
        'state': 'Gandaki',
        'zip_code': '33700'
    },
    # Add more as needed
]

# Insert data
for data in students_data:
    student = Student(**data)
    student.save()
    print(f"Added student: {student.firstname} {student.lastname}")

print("Sample data inserted successfully!")