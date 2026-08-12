"""
Registers our models with Django's built-in admin site (/django-admin/).

This is a separate, developer-facing back office that Django generates for
free. The green dashboard we built by hand is the one staff actually use.
"""

from django.contrib import admin

from .models import Appointment, Contact, Doctor, Patient


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialization', 'mobile', 'consultation_fee', 'is_available')
    list_filter = ('is_available', 'specialization')
    search_fields = ('name', 'specialization', 'mobile')


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('name', 'gender', 'age', 'blood_group', 'mobile')
    list_filter = ('gender', 'blood_group')
    search_fields = ('name', 'mobile', 'address')


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'date', 'time', 'status')
    list_filter = ('status', 'date', 'doctor')
    search_fields = ('patient__name', 'doctor__name', 'reason')
    autocomplete_fields = ('doctor', 'patient')


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('subject', 'name', 'email', 'msgdate', 'is_read')
    list_filter = ('is_read', 'msgdate')
    search_fields = ('name', 'email', 'subject', 'message')
