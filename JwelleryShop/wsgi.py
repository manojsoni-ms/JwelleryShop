"""WSGI config for JwelleryShop project."""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "JwelleryShop.settings")
application = get_wsgi_application()
