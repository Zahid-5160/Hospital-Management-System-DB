"""
Top-level URL map for the whole project.

Django starts here on every request, then hands anything that is not
/django-admin/ over to the hospitals app's own urls.py.
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('', include('hospitals.urls')),
]
