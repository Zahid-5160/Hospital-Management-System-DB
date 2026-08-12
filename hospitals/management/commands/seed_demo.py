"""
A custom manage.py command that fills the database with realistic sample data,
so a fresh copy of the project has something to look at.

    python manage.py seed_demo
    python manage.py seed_demo --fresh     (wipe hospital data first)
"""

import random
from datetime import time, timedelta

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from django.utils import timezone

from hospitals.models import Appointment, Contact, Doctor, Patient

DOCTORS = [
    ("Anita Sharma", "Cardiologist", "+91 98200 11223", 900),
    ("Rahul Verma", "Orthopaedic Surgeon", "+91 98200 11224", 750),
    ("Priya Nair", "Paediatrician", "+91 98200 11225", 600),
    ("Imran Qureshi", "Dermatologist", "+91 98200 11226", 700),
    ("Meera Iyer", "Neurologist", "+91 98200 11227", 1200),
    ("Sanjay Patel", "General Physician", "+91 98200 11228", 400),
    ("Fatima Ansari", "Gynaecologist", "+91 98200 11229", 850),
    ("Vikram Rao", "ENT Specialist", "+91 98200 11230", 550),
]

PATIENTS = [
    ("Ravi Kumar", "Male", 34, "O+", "12 Indiranagar, Bangalore"),
    ("Sunita Devi", "Female", 51, "B+", "44 Koramangala, Bangalore"),
    ("Arjun Mehta", "Male", 8, "A+", "9 Jayanagar, Bangalore"),
    ("Kavita Joshi", "Female", 29, "AB+", "77 Whitefield, Bangalore"),
    ("Deepak Singh", "Male", 62, "O-", "3 HSR Layout, Bangalore"),
    ("Neha Gupta", "Female", 41, "A-", "18 Malleswaram, Bangalore"),
    ("Farhan Ali", "Male", 23, "B-", "56 Basavanagudi, Bangalore"),
    ("Lakshmi Menon", "Female", 67, "AB-", "21 Rajajinagar, Bangalore"),
    ("Rohit Chauhan", "Male", 15, "O+", "88 Marathahalli, Bangalore"),
    ("Anjali Dubey", "Female", 37, "A+", "5 Banashankari, Bangalore"),
    ("Suresh Yadav", "Male", 45, "B+", "31 JP Nagar, Bangalore"),
    ("Pooja Saxena", "Female", 26, "O+", "64 Yelahanka, Bangalore"),
]

REASONS = [
    "Routine check-up", "Follow-up visit", "Chest pain", "Persistent cough",
    "Fracture review", "Skin rash", "Headache and dizziness", "Blood pressure review",
    "Vaccination", "Post-surgery review",
]

ENQUIRIES = [
    ("Ramesh Tiwari", "Visiting hours", "What are the visiting hours for the general ward on Sundays?"),
    ("Sophia D'Souza", "Insurance accepted?", "Do you accept cashless treatment under my health insurance policy?"),
    ("Ajay Bhatt", "Ambulance service", "Is an ambulance available at night for the Whitefield area?"),
    ("Nusrat Khan", "Appointment change", "I need to move my appointment with Dr. Nair to next week. How do I do that?"),
    ("Gopal Reddy", "Health check package", "Could you send me the price list for the full body health check-up?"),
]


class Command(BaseCommand):
    help = "Fill the database with sample doctors, patients, appointments and enquiries."

    def add_arguments(self, parser):
        parser.add_argument(
            '--fresh',
            action='store_true',
            help="Delete existing hospital records before seeding.",
        )

    def handle(self, *args, **options):
        random.seed(7)

        if options['fresh']:
            Appointment.objects.all().delete()
            Doctor.objects.all().delete()
            Patient.objects.all().delete()
            Contact.objects.all().delete()
            self.stdout.write(self.style.WARNING("Cleared existing hospital records."))

        # --- Doctors -------------------------------------------------------
        doctors = []
        for name, spec, mobile, fee in DOCTORS:
            doctor, _ = Doctor.objects.get_or_create(
                name=name,
                defaults={
                    'specialization': spec,
                    'mobile': mobile,
                    'email': name.lower().replace(' ', '.').replace("'", '') + "@ifza.example",
                    'consultation_fee': fee,
                    'is_available': True,
                },
            )
            doctors.append(doctor)
        # One doctor off duty, so the "available" filter is visibly doing something.
        Doctor.objects.filter(name="Vikram Rao").update(is_available=False)

        # --- Patients ------------------------------------------------------
        patients = []
        for i, (name, gender, age, blood, address) in enumerate(PATIENTS):
            patient, _ = Patient.objects.get_or_create(
                name=name,
                defaults={
                    'gender': gender,
                    'age': age,
                    'blood_group': blood,
                    'mobile': f"+91 90000 {10000 + i}",
                    'email': name.lower().replace(' ', '.') + "@example.com",
                    'address': address,
                },
            )
            patients.append(patient)

        # --- Appointments --------------------------------------------------
        today = timezone.localdate()
        slots = [time(9, 0), time(10, 30), time(11, 0), time(14, 0), time(15, 30), time(16, 45)]
        created = 0
        taken = set()

        for offset in range(-6, 9):          # a fortnight either side of today
            day = today + timedelta(days=offset)
            for _ in range(random.randint(1, 3)):
                doctor = random.choice([d for d in doctors if d.is_available])
                slot = random.choice(slots)
                if (doctor.id, day, slot) in taken:
                    continue
                taken.add((doctor.id, day, slot))

                if offset < 0:
                    status = random.choice([Appointment.COMPLETED, Appointment.COMPLETED,
                                            Appointment.CANCELLED])
                else:
                    status = Appointment.SCHEDULED

                Appointment.objects.create(
                    doctor=doctor,
                    patient=random.choice(patients),
                    date=day,
                    time=slot,
                    reason=random.choice(REASONS),
                    status=status,
                )
                created += 1

        # --- Enquiries -----------------------------------------------------
        for i, (name, subject, body) in enumerate(ENQUIRIES):
            Contact.objects.get_or_create(
                subject=subject,
                defaults={
                    'name': name,
                    'contact': f"+91 87000 {20000 + i}",
                    'email': name.lower().replace(' ', '.').replace("'", '') + "@example.com",
                    'message': body,
                    'msgdate': today - timedelta(days=i),
                    'is_read': i >= 3,          # first three stay unread
                },
            )

        self.stdout.write(self.style.SUCCESS(
            f"Seeded {Doctor.objects.count()} doctors, {Patient.objects.count()} patients, "
            f"{created} appointments and {Contact.objects.count()} enquiries."
        ))

        if not User.objects.filter(is_staff=True).exists():
            self.stdout.write(self.style.WARNING(
                "\nNo staff account exists yet. Create one with:\n"
                "    python manage.py createsuperuser"
            ))
