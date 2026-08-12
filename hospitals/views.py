"""
Views: the functions that answer a web request.

Every function here receives a `request` (what the browser asked for) and
returns a response (usually a rendered HTML page, sometimes a redirect).
"""

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import user_passes_test
from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import AdminLoginForm, AppointmentForm, ContactForm, DoctorForm, PatientForm
from .models import Appointment, Contact, Doctor, Patient

PAGE_SIZE = 10


def staff_required(view_func):
    """Only a logged-in staff account may open the page; others go to the login screen."""
    return user_passes_test(
        lambda u: u.is_active and u.is_staff,
        login_url='login',
    )(view_func)


def paginate(request, queryset):
    """Cut a long list into pages of PAGE_SIZE rows and return the requested page."""
    return Paginator(queryset, PAGE_SIZE).get_page(request.GET.get('page'))


# ---------------------------------------------------------------------------
# Public pages
# ---------------------------------------------------------------------------

def Index(request):
    context = {
        'doctor_count': Doctor.objects.filter(is_available=True).count(),
        'patient_count': Patient.objects.count(),
        'appointment_count': Appointment.objects.count(),
        'specialities': (
            Doctor.objects.filter(is_available=True)
            .values('specialization')
            .annotate(total=Count('id'))
            .order_by('-total')[:6]
        ),
    }
    return render(request, 'index.html', context)


def About(request):
    return render(request, 'about.html')


def public_doctors(request):
    """A public directory so visitors can see who they can book with."""
    query = request.GET.get('q', '').strip()
    doctors = Doctor.objects.filter(is_available=True)
    if query:
        doctors = doctors.filter(Q(name__icontains=query) | Q(specialization__icontains=query))
    return render(request, 'doctors.html', {'doctors': doctors, 'query': query})


def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Thanks! Your message has been sent. We will get back to you soon.")
        return redirect('contact')
    if request.method == 'POST':
        messages.error(request, "Please correct the highlighted fields and try again.")
    return render(request, 'contact.html', {'form': form})


# ---------------------------------------------------------------------------
# Authentication
# ---------------------------------------------------------------------------

def adminlogin(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('admin_home')

    form = AdminLoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = authenticate(
            request,
            username=form.cleaned_data['username'],
            password=form.cleaned_data['password'],
        )
        if user is None:
            messages.error(request, "Wrong username or password.")
        elif not user.is_staff:
            messages.error(request, "This account does not have admin access.")
        else:
            login(request, user)
            messages.success(request, f"Welcome back, {user.get_username()}!")
            return redirect(request.GET.get('next') or 'admin_home')

    return render(request, 'login.html', {'form': form})


@require_POST
def Logout(request):
    logout(request)
    messages.info(request, "You have been signed out.")
    return redirect('index')


# ---------------------------------------------------------------------------
# Dashboard
# ---------------------------------------------------------------------------

@staff_required
def admin_home(request):
    today = timezone.localdate()
    upcoming = (
        Appointment.objects
        .filter(status=Appointment.SCHEDULED, date__gte=today)
        .select_related('doctor', 'patient')
    )
    context = {
        'doctor_count': Doctor.objects.count(),
        'patient_count': Patient.objects.count(),
        'appointment_count': Appointment.objects.count(),
        'unread_count': Contact.objects.filter(is_read=False).count(),
        'today_count': upcoming.filter(date=today).count(),
        'today_appointments': upcoming.filter(date=today)[:6],
        'upcoming_appointments': upcoming.filter(date__gt=today)[:6],
        'recent_patients': Patient.objects.order_by('-created_at')[:5],
        'busiest_doctors': (
            Doctor.objects
            .annotate(total=Count('appointments'))
            .filter(total__gt=0)
            .order_by('-total')[:5]
        ),
    }
    return render(request, 'admin_home.html', context)


# ---------------------------------------------------------------------------
# Doctors
# ---------------------------------------------------------------------------

@staff_required
def add_doctor(request):
    form = DoctorForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        doctor = form.save()
        messages.success(request, f"Dr. {doctor.name} has been added.")
        return redirect('view_doctor')
    return render(request, 'doctor_form.html', {'form': form, 'mode': 'add'})


@staff_required
def view_doctor(request):
    query = request.GET.get('q', '').strip()
    # annotate() groups the query, which discards Meta.ordering — so re-state it,
    # otherwise pagination can show the same row on two different pages.
    doctors = Doctor.objects.annotate(total_appointments=Count('appointments')).order_by('name')
    if query:
        doctors = doctors.filter(
            Q(name__icontains=query)
            | Q(specialization__icontains=query)
            | Q(mobile__icontains=query)
        )
    return render(request, 'view_doctor.html', {'page': paginate(request, doctors), 'query': query})


@staff_required
def edit_doctor(request, pid):
    doctor = get_object_or_404(Doctor, id=pid)
    form = DoctorForm(request.POST or None, instance=doctor)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, f"Dr. {doctor.name}'s details were updated.")
        return redirect('view_doctor')
    return render(request, 'doctor_form.html', {'form': form, 'mode': 'edit', 'doctor': doctor})


@staff_required
@require_POST
def Delete_Doctor(request, pid):
    doctor = get_object_or_404(Doctor, id=pid)
    name = doctor.name
    doctor.delete()
    messages.success(request, f"Dr. {name} and their appointments were deleted.")
    return redirect('view_doctor')


# ---------------------------------------------------------------------------
# Patients
# ---------------------------------------------------------------------------

@staff_required
def add_patient(request):
    form = PatientForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        patient = form.save()
        messages.success(request, f"{patient.name} has been registered.")
        return redirect('view_patient')
    return render(request, 'patient_form.html', {'form': form, 'mode': 'add'})


@staff_required
def view_patient(request):
    query = request.GET.get('q', '').strip()
    patients = Patient.objects.annotate(total_appointments=Count('appointments')).order_by('name')
    if query:
        patients = patients.filter(
            Q(name__icontains=query)
            | Q(mobile__icontains=query)
            | Q(address__icontains=query)
            | Q(blood_group__iexact=query)
        )
    return render(request, 'view_patient.html', {'page': paginate(request, patients), 'query': query})


@staff_required
def edit_patient(request, pid):
    patient = get_object_or_404(Patient, id=pid)
    form = PatientForm(request.POST or None, instance=patient)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, f"{patient.name}'s details were updated.")
        return redirect('view_patient')
    return render(request, 'patient_form.html', {'form': form, 'mode': 'edit', 'patient': patient})


@staff_required
@require_POST
def Delete_Patient(request, pid):
    patient = get_object_or_404(Patient, id=pid)
    name = patient.name
    patient.delete()
    messages.success(request, f"{name} and their appointments were deleted.")
    return redirect('view_patient')


# ---------------------------------------------------------------------------
# Appointments
# ---------------------------------------------------------------------------

@staff_required
def add_appointment(request):
    form = AppointmentForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        appointment = form.save()
        messages.success(
            request,
            f"Appointment booked for {appointment.patient.name} with Dr. {appointment.doctor.name}.",
        )
        return redirect('view_appointment')
    return render(request, 'appointment_form.html', {'form': form, 'mode': 'add'})


@staff_required
def view_appointment(request):
    query = request.GET.get('q', '').strip()
    status = request.GET.get('status', '').strip()
    appointments = Appointment.objects.select_related('doctor', 'patient')
    if query:
        appointments = appointments.filter(
            Q(doctor__name__icontains=query)
            | Q(patient__name__icontains=query)
            | Q(reason__icontains=query)
        )
    if status in dict(Appointment.STATUS_CHOICES):
        appointments = appointments.filter(status=status)

    context = {
        'page': paginate(request, appointments),
        'query': query,
        'status': status,
        'status_choices': Appointment.STATUS_CHOICES,
    }
    return render(request, 'view_appointment.html', context)


@staff_required
def edit_appointment(request, pid):
    appointment = get_object_or_404(Appointment, id=pid)
    form = AppointmentForm(request.POST or None, instance=appointment)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "The appointment was updated.")
        return redirect('view_appointment')
    return render(
        request,
        'appointment_form.html',
        {'form': form, 'mode': 'edit', 'appointment': appointment},
    )


@staff_required
@require_POST
def set_appointment_status(request, pid, status):
    appointment = get_object_or_404(Appointment, id=pid)
    if status not in dict(Appointment.STATUS_CHOICES):
        messages.error(request, "Unknown appointment status.")
    else:
        appointment.status = status
        appointment.save(update_fields=['status'])
        messages.success(request, f"Appointment marked as {status.lower()}.")
    return redirect('view_appointment')


@staff_required
@require_POST
def Delete_Appointment(request, pid):
    get_object_or_404(Appointment, id=pid).delete()
    messages.success(request, "The appointment was deleted.")
    return redirect('view_appointment')


# ---------------------------------------------------------------------------
# Visitor messages ("queries")
# ---------------------------------------------------------------------------

@staff_required
def unread_queries(request):
    contacts = Contact.objects.filter(is_read=False)
    return render(
        request,
        'queries_list.html',
        {'page': paginate(request, contacts), 'box': 'unread'},
    )


@staff_required
def read_queries(request):
    contacts = Contact.objects.filter(is_read=True)
    return render(
        request,
        'queries_list.html',
        {'page': paginate(request, contacts), 'box': 'read'},
    )


@staff_required
def view_queries(request, pid):
    contact_msg = get_object_or_404(Contact, id=pid)
    if not contact_msg.is_read:
        contact_msg.is_read = True
        contact_msg.save(update_fields=['is_read'])
    return render(request, 'view_queries.html', {'contact': contact_msg})


@staff_required
@require_POST
def mark_query_unread(request, pid):
    contact_msg = get_object_or_404(Contact, id=pid)
    contact_msg.is_read = False
    contact_msg.save(update_fields=['is_read'])
    messages.success(request, "Message moved back to the unread box.")
    return redirect('unread_queries')


@staff_required
@require_POST
def delete_query(request, pid):
    get_object_or_404(Contact, id=pid).delete()
    messages.success(request, "The message was deleted.")
    return redirect('unread_queries')
