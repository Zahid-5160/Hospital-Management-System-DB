"""
Django settings for the HospitalManagementSystem project.

This file is the project's control panel: which apps are switched on, where the
database lives, where templates and images are found, and so on. Django reads
it once when the server starts.
"""

import os
from pathlib import Path

# BASE_DIR is the folder that contains manage.py. Every other path is built
# from it, so the project works no matter where you copy it.
BASE_DIR = Path(__file__).resolve().parent.parent


# --- Security -------------------------------------------------------------
# In real deployments these come from environment variables so that secrets
# never sit in the source code. The fallbacks keep local development easy.
SECRET_KEY = os.environ.get(
    'DJANGO_SECRET_KEY',
    'django-insecure-s&!oztdvi5x_hb8f)h=r-@&d4&-37jcy30+xm8ix0k_s@awndx',
)

DEBUG = os.environ.get('DJANGO_DEBUG', 'True').lower() in ('1', 'true', 'yes')

# Which web addresses are allowed to serve this site. Left empty during
# development, where Django already permits localhost and 127.0.0.1 by itself.
ALLOWED_HOSTS = [h for h in os.environ.get('DJANGO_ALLOWED_HOSTS', '').split(',') if h]


# --- Applications ---------------------------------------------------------

INSTALLED_APPS = [
    'hospitals',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'HospitalManagementSystem.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                # Ours: puts the unread-message count on every admin page.
                'hospitals.context_processors.sidebar_badges',
            ],
        },
    },
]

WSGI_APPLICATION = 'HospitalManagementSystem.wsgi.application'


# --- Database -------------------------------------------------------------
# SQLite is a database kept in a single file (db.sqlite3). No server to install.

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# --- Password rules -------------------------------------------------------

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


# --- Language and time ----------------------------------------------------

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_TZ = True


# --- Static files (CSS, JavaScript, images) -------------------------------

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'   # only used by `collectstatic` for deployment


# --- Login redirects ------------------------------------------------------

LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'admin_home'
LOGOUT_REDIRECT_URL = 'index'


# --- Message styling ------------------------------------------------------
# Maps Django's message levels onto the CSS classes used by the new UI.

from django.contrib.messages import constants as message_constants  # noqa: E402

MESSAGE_TAGS = {
    message_constants.DEBUG: 'toast--info',
    message_constants.INFO: 'toast--info',
    message_constants.SUCCESS: 'toast--success',
    message_constants.WARNING: 'toast--warning',
    message_constants.ERROR: 'toast--error',
}


# --- Misc -----------------------------------------------------------------

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
