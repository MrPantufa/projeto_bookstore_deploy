import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "django-insecure-f*k@=53bc5!shef1-6w+m$-g)kspbaljz%8k4(j7iuc-u2_dyd"
DEBUG = True
ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "order",
    "product",
    "rest_framework",
    "rest_framework.authtoken",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "bookstore.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "bookstore.wsgi.application"

DATABASES = {
    "default": {
        "ENGINE": os.environ.get("SQL_ENGINE", "django.db.backends.sqlite3"),
        "NAME": os.environ.get("SQL_DATABASE", BASE_DIR / "db.sqlite3"),
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "pt-br"
TIME_ZONE = "America/Sao_Paulo"
USE_I18N = True
USE_L10N = True
USE_TZ = True

STATIC_URL = "/static/"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.TokenAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ],
}
# ----- Heroku/WhiteNoise/Deploy overrides -----
import os

# DEBUG por variável de ambiente (padrão False em produção)
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# SECRET_KEY vem de Config Vars (mantém a existente como fallback para dev)
SECRET_KEY = os.getenv("SECRET_KEY", SECRET_KEY)

# Host do Heroku (ex: app.herokuapp.com)
heroku_host = os.getenv("HEROKU_HOST", "")
if heroku_host and heroku_host not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append(heroku_host)

# WhiteNoise logo após SecurityMiddleware
if "whitenoise.middleware.WhiteNoiseMiddleware" not in MIDDLEWARE:
    MIDDLEWARE.insert(1, "whitenoise.middleware.WhiteNoiseMiddleware")

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"
# ----- end overrides -----
# ----- PythonAnywhere host (opcional) -----
pa_host = os.getenv("PA_HOST", "")
if pa_host and pa_host not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append(pa_host)
# --- DRF defaults (pagination/token) ---
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 5,
}
# ----- PythonAnywhere / produção -----
import os

# DEBUG controlado por env (padrão False)
try:
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
except Exception:
    DEBUG = False

# SECRET_KEY vindo do env (mantém fallback do settings)
try:
    SECRET_KEY = os.getenv("SECRET_KEY", SECRET_KEY)
except Exception:
    pass

# Aceitar host do PythonAnywhere via env (PA_HOST)
try:
    pa_host = os.getenv("PA_HOST", "")
    if pa_host and pa_host not in ALLOWED_HOSTS:
        ALLOWED_HOSTS.append(pa_host)
except Exception:
    pass
# ----- fim -----
