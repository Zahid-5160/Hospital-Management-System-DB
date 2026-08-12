"""
Forms: the layer that checks whatever a human typed before it reaches the database.

A ModelForm is built automatically from a model, so we never repeat the field
list twice. `clean_*` and `clean` methods are where our own rules live; if they
raise ValidationError, Django shows the message next to the field instead of
saving bad data.
"""

from django import forms
from django.utils import timezone

from .models import Appointment, Contact, Doctor, Patient

TEXT_INPUT = {'class': 'field__input'}
SELECT_INPUT = {'class': 'field__input field__input--select'}


class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['name', 'specialization', 'mobile', 'email', 'consultation_fee', 'is_available']
        widgets = {
            'name': forms.TextInput(attrs={**TEXT_INPUT, 'placeholder': 'e.g. Anita Sharma'}),
            'specialization': forms.TextInput(attrs={**TEXT_INPUT, 'placeholder': 'e.g. Cardiologist'}),
            'mobile': forms.TextInput(attrs={**TEXT_INPUT, 'placeholder': '+91 98765 43210'}),
            'email': forms.EmailInput(attrs={**TEXT_INPUT, 'placeholder': 'doctor@hospital.com'}),
            'consultation_fee': forms.NumberInput(attrs={**TEXT_INPUT, 'step': '0.01', 'min': '0'}),
            'is_available': forms.CheckboxInput(attrs={'class': 'field__checkbox'}),
        }

    def clean_name(self):
        # Store "Anita Sharma", never "  anita   sharma  ".
        return ' '.join(self.cleaned_data['name'].split()).title()


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['name', 'gender', 'age', 'blood_group', 'mobile', 'email', 'address']
        widgets = {
            'name': forms.TextInput(attrs={**TEXT_INPUT, 'placeholder': 'e.g. Ravi Kumar'}),
            'gender': forms.Select(attrs=SELECT_INPUT),
            'age': forms.NumberInput(attrs={**TEXT_INPUT, 'min': '0', 'max': '130'}),
            'blood_group': forms.Select(attrs=SELECT_INPUT),
            'mobile': forms.TextInput(attrs={**TEXT_INPUT, 'placeholder': '+91 98765 43210'}),
            'email': forms.EmailInput(attrs={**TEXT_INPUT, 'placeholder': 'patient@example.com'}),
            'address': forms.Textarea(attrs={**TEXT_INPUT, 'rows': 3, 'placeholder': 'House, street, city'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['blood_group'].choices = [('', 'Not known')] + list(Patient.BLOOD_GROUP_CHOICES)
        self.fields['gender'].choices = [('', 'Select gender')] + list(Patient.GENDER_CHOICES)

    def clean_name(self):
        return ' '.join(self.cleaned_data['name'].split()).title()


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['doctor', 'patient', 'date', 'time', 'reason', 'status']
        widgets = {
            'doctor': forms.Select(attrs=SELECT_INPUT),
            'patient': forms.Select(attrs=SELECT_INPUT),
            'date': forms.DateInput(attrs={**TEXT_INPUT, 'type': 'date'}),
            'time': forms.TimeInput(attrs={**TEXT_INPUT, 'type': 'time'}),
            'reason': forms.TextInput(attrs={**TEXT_INPUT, 'placeholder': 'e.g. Routine check-up'}),
            'status': forms.Select(attrs=SELECT_INPUT),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Only doctors marked available can take a new booking, but keep the
        # currently selected doctor in the list when editing an old record.
        available = Doctor.objects.filter(is_available=True)
        if self.instance.pk and self.instance.doctor_id:
            available = available | Doctor.objects.filter(pk=self.instance.doctor_id)
        self.fields['doctor'].queryset = available.distinct()
        self.fields['doctor'].empty_label = "Select a doctor"
        self.fields['patient'].empty_label = "Select a patient"

    def clean_date(self):
        date = self.cleaned_data['date']
        if not self.instance.pk and date < timezone.localdate():
            raise forms.ValidationError("An appointment cannot be booked in the past.")
        return date

    def clean(self):
        cleaned = super().clean()
        doctor, date, time = cleaned.get('doctor'), cleaned.get('date'), cleaned.get('time')
        status = cleaned.get('status', Appointment.SCHEDULED)

        if doctor and date and time and status != Appointment.CANCELLED:
            clash = Appointment.objects.filter(
                doctor=doctor, date=date, time=time
            ).exclude(status=Appointment.CANCELLED)
            if self.instance.pk:
                clash = clash.exclude(pk=self.instance.pk)
            if clash.exists():
                raise forms.ValidationError(
                    f"Dr. {doctor.name} already has an appointment at that date and time. "
                    "Please pick another slot."
                )
        return cleaned


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'contact', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={**TEXT_INPUT, 'placeholder': 'Your full name'}),
            'contact': forms.TextInput(attrs={**TEXT_INPUT, 'placeholder': 'Your phone number'}),
            'email': forms.EmailInput(attrs={**TEXT_INPUT, 'placeholder': 'you@example.com'}),
            'subject': forms.TextInput(attrs={**TEXT_INPUT, 'placeholder': 'What is this about?'}),
            'message': forms.Textarea(attrs={**TEXT_INPUT, 'rows': 5, 'placeholder': 'Write your message here...'}),
        }
        labels = {'contact': 'Phone number'}


class AdminLoginForm(forms.Form):
    """Not a ModelForm — it does not save anything, it only collects credentials."""

    username = forms.CharField(
        widget=forms.TextInput(attrs={**TEXT_INPUT, 'placeholder': 'Username', 'autofocus': True})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={**TEXT_INPUT, 'placeholder': 'Password'})
    )
