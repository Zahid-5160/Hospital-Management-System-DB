"""
URL map for the hospitals app.

Each `path()` connects a web address to the view function that answers it.
The `name=` is a nickname: templates write {% url 'view_doctor' %} instead of
hard-coding "/doctors/", so changing an address never breaks a link.
"""

from django.urls import path

from . import views

urlpatterns = [
    # Public pages
    path('', views.Index, name='index'),
    path('about/', views.About, name='about'),
    path('doctors/', views.public_doctors, name='public_doctors'),
    path('contact/', views.contact, name='contact'),

    # Authentication
    path('login/', views.adminlogin, name='login'),
    path('logout/', views.Logout, name='logout'),

    # Dashboard
    path('dashboard/', views.admin_home, name='admin_home'),

    # Doctors
    path('dashboard/doctors/', views.view_doctor, name='view_doctor'),
    path('dashboard/doctors/add/', views.add_doctor, name='add_doctor'),
    path('dashboard/doctors/<int:pid>/edit/', views.edit_doctor, name='edit_doctor'),
    path('dashboard/doctors/<int:pid>/delete/', views.Delete_Doctor, name='delete_doctor'),

    # Patients
    path('dashboard/patients/', views.view_patient, name='view_patient'),
    path('dashboard/patients/add/', views.add_patient, name='add_patient'),
    path('dashboard/patients/<int:pid>/edit/', views.edit_patient, name='edit_patient'),
    path('dashboard/patients/<int:pid>/delete/', views.Delete_Patient, name='delete_patient'),

    # Appointments
    path('dashboard/appointments/', views.view_appointment, name='view_appointment'),
    path('dashboard/appointments/add/', views.add_appointment, name='add_appointment'),
    path('dashboard/appointments/<int:pid>/edit/', views.edit_appointment, name='edit_appointment'),
    path('dashboard/appointments/<int:pid>/delete/', views.Delete_Appointment, name='delete_appointment'),
    path(
        'dashboard/appointments/<int:pid>/status/<str:status>/',
        views.set_appointment_status,
        name='appointment_status',
    ),

    # Visitor messages
    path('dashboard/messages/unread/', views.unread_queries, name='unread_queries'),
    path('dashboard/messages/read/', views.read_queries, name='read_queries'),
    path('dashboard/messages/<int:pid>/', views.view_queries, name='view_queries'),
    path('dashboard/messages/<int:pid>/unread/', views.mark_query_unread, name='mark_query_unread'),
    path('dashboard/messages/<int:pid>/delete/', views.delete_query, name='delete_query'),
]
