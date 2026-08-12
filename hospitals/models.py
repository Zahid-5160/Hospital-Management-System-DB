"""
Database models for the Hospital Management System.

A "model" is a Python class that describes one table in the database.
Each attribute on the class becomes one column in that table.
Django reads these classes and writes the actual SQL for us.
"""

from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator
from django.db import models
from django.utils import timezone

# Phone numbers are stored as text, not numbers, so that a leading zero or a
# country code such as "+91" survives being saved.
phone_validator = RegexValidator(
    regex=r'^\+?[0-9][0-9\s\-]{6,18}$',
    message="Enter a valid phone number, for example +91 98765 43210.",
)


class Doctor(models.Model):
    """One row per doctor working at the hospital."""

    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    mobile = models.CharField(max_length=20, validators=[phone_validator])
    email = models.EmailField(blank=True)
    consultation_fee = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)],
    )
    is_available = models.BooleanField(
        default=True,
        help_text="Untick to hide this doctor from new appointment bookings.",
    )
    created_at = models.DateTimeField(default=timezone.now, editable=False)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"Dr. {self.name} ({self.specialization})"

    @property
    def appointment_count(self):
        return self.appointments.count()


class Patient(models.Model):
    """One row per patient registered at the hospital."""

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    BLOOD_GROUP_CHOICES = [
        ('A+', 'A+'), ('A-', 'A-'),
        ('B+', 'B+'), ('B-', 'B-'),
        ('AB+', 'AB+'), ('AB-', 'AB-'),
        ('O+', 'O+'), ('O-', 'O-'),
    ]

    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    age = models.PositiveIntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(130)],
    )
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUP_CHOICES, blank=True)
    mobile = models.CharField(max_length=20, validators=[phone_validator])
    email = models.EmailField(blank=True)
    address = models.CharField(max_length=255)
    created_at = models.DateTimeField(default=timezone.now, editable=False)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

    @property
    def appointment_count(self):
        return self.appointments.count()


class Appointment(models.Model):
    """Links one patient to one doctor at a specific date and time."""

    SCHEDULED = 'Scheduled'
    COMPLETED = 'Completed'
    CANCELLED = 'Cancelled'
    STATUS_CHOICES = [
        (SCHEDULED, 'Scheduled'),
        (COMPLETED, 'Completed'),
        (CANCELLED, 'Cancelled'),
    ]

    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    date = models.DateField()
    time = models.TimeField()
    reason = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=SCHEDULED)
    created_at = models.DateTimeField(default=timezone.now, editable=False)

    class Meta:
        ordering = ['-date', '-time']
        constraints = [
            # The database itself refuses to give one doctor two live
            # appointments in the same slot. Cancelled ones free the slot again.
            models.UniqueConstraint(
                fields=['doctor', 'date', 'time'],
                condition=~models.Q(status='Cancelled'),
                name='unique_active_doctor_slot',
            )
        ]

    def __str__(self):
        return f"{self.patient.name} with Dr. {self.doctor.name} on {self.date}"

    @property
    def is_past(self):
        return self.date < timezone.localdate()


class Contact(models.Model):
    """A message sent by a visitor through the public Contact page."""

    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=20)
    email = models.EmailField(max_length=100)
    subject = models.CharField(max_length=150)
    message = models.TextField(max_length=1000)
    msgdate = models.DateField(default=timezone.localdate)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-msgdate', '-id']
        verbose_name = "Contact message"

    def __str__(self):
        return f"{self.subject} — {self.name}"
