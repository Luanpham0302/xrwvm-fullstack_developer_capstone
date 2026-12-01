from .settings import *
import os

DEBUG = False

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY") or os.urandom(32).hex()

ALLOWED_HOSTS = os.environ.get(
    "DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1"
).split(",")

MIDDLEWARE.insert(
    1, "whitenoise.middleware.WhiteNoiseMiddleware"
)

if "django.middleware.csrf.CsrfViewMiddleware" not in MIDDLEWARE:
    MIDDLEWARE.insert(
        3, "django.middleware.csrf.CsrfViewMiddleware"
    )

CSRF_TRUSTED_ORIGINS = [
    origin for origin in
    os.environ.get("DJANGO_CSRF_ORIGINS", "").split(",")
    if origin
]
