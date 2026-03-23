"""
Django settings for JwelleryShop project — Pooja Jewellers.
Optimized for clean, modular configuration.
"""

import os
from pathlib import Path

# ─── Base Directory ────────────────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent.parent

# ─── Security ──────────────────────────────────────────────────────────────────
SECRET_KEY = "django-insecure-pooja-jewellers-secret-key-change-in-production"
DEBUG = True
ALLOWED_HOSTS = ["*"]

# ─── Applications ──────────────────────────────────────────────────────────────
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "shop",
]

# ─── Middleware ────────────────────────────────────────────────────────────────
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "shop.middleware.LanguageMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "JwelleryShop.urls"

# ─── Templates ─────────────────────────────────────────────────────────────────
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                # Custom: injects shop_details & categories into every template
                "shop.context_processors.global_context",
            ],
        },
    },
]

WSGI_APPLICATION = "JwelleryShop.wsgi.application"

# ─── Database ──────────────────────────────────────────────────────────────────
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# ─── Auth Validators ───────────────────────────────────────────────────────────
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# ─── Internationalisation ──────────────────────────────────────────────────────
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Kolkata"
USE_I18N = True
USE_TZ = True

# ─── Static Files ──────────────────────────────────────────────────────────────
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"

# ─── Media Files ───────────────────────────────────────────────────────────────
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ─── Business Configuration (easy to modify) ──────────────────────────────────
SHOP_NAME = "Pooja Jewellers"
SHOP_TAGLINE = "Timeless Elegance, Crafted with Love"
SHOP_PHONE = "+91 98765 43210"
SHOP_WHATSAPP = "919876543210"  # No + or spaces, used in wa.me link
SHOP_EMAIL = "info@poojajewellers.com"
SHOP_ADDRESS = "123, Gold Street, Jewellers Market, Mumbai - 400001, Maharashtra"
SHOP_MAP_EMBED = "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3773.6!2d72.8!3d18.9!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x0%3A0x0!2zMTjCsDU0JzAwLjAiTiA3MsKwNDgnMDAuMCJF!5e0!3m2!1sen!2sin!4v1234567890"

SHOP_HOURS = [
    {"day": "Monday – Saturday", "time": "10:00 AM – 8:00 PM"},
    {"day": "Sunday", "time": "11:00 AM – 6:00 PM"},
]

SOCIAL_LINKS = {
    "instagram": "https://instagram.com/poojajewellers",
    "facebook": "https://facebook.com/poojajewellers",
    "youtube": "https://youtube.com/@poojajewellers",
    "pinterest": "https://pinterest.com/poojajewellers",
}

# Gold price (static fallback; can be replaced with API)
GOLD_PRICE_22K = "₹6,450 / gram"
GOLD_PRICE_24K = "₹7,020 / gram"
GOLD_PRICE_DATE = "20 March 2026"
