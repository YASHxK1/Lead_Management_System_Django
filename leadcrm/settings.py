"""
Django settings for leadcrm project.
This file contains all the configuration for our Lead Management System.
"""

from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
# BASE_DIR points to the root folder of our project
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
# In a real project, you would put this in an environment variable
SECRET_KEY = 'django-insecure-change-this-in-production-abc123xyz'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

# Which hosts/domains this Django app can serve
ALLOWED_HOSTS = ['*']  # Allow all hosts for development


# -------------------------------------------------------
# Application definition - all the apps used in this project
# -------------------------------------------------------
INSTALLED_APPS = [
    # Django's built-in apps
    'django.contrib.admin',       # Admin panel
    'django.contrib.auth',        # Authentication system
    'django.contrib.contenttypes',
    'django.contrib.sessions',    # Session management
    'django.contrib.messages',    # Flash messages
    'django.contrib.staticfiles', # Static files (CSS, JS, images)

    # Our custom app
    'leads',  # The leads management app
]

# Middleware - these run on every request/response
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Points to our main URL configuration file
ROOT_URLCONF = 'leadcrm.urls'

# Template settings - tells Django where to find HTML templates
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Look for templates in a 'templates' folder at the project root
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# WSGI application path
WSGI_APPLICATION = 'leadcrm.wsgi.application'


# -------------------------------------------------------
# Database Configuration - Using SQLite (simple, no setup needed)
# -------------------------------------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',  # SQLite database engine
        'NAME': BASE_DIR / 'db.sqlite3',          # Database file in project root
    }
}


# -------------------------------------------------------
# Password validation - Django's built-in validators
# -------------------------------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# -------------------------------------------------------
# Internationalization
# -------------------------------------------------------
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True


# -------------------------------------------------------
# Static files (CSS, JavaScript, Images)
# -------------------------------------------------------
STATIC_URL = '/static/'

# Where Django looks for static files during development
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

# Where static files are collected for production
STATIC_ROOT = BASE_DIR / 'staticfiles'


# -------------------------------------------------------
# Login/Logout redirect URLs
# -------------------------------------------------------
# After login, redirect to the lead list page
LOGIN_REDIRECT_URL = '/leads/'

# After logout, redirect to the login page
LOGOUT_REDIRECT_URL = '/accounts/login/'

# If user tries to access a protected page, redirect to login
LOGIN_URL = '/accounts/login/'


# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
