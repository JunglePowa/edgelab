from __future__ import annotations

import os

from .base import *  # noqa: F403
from .base import env_bool

DEBUG = False
SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]
ALLOWED_HOSTS = [
    host.strip() for host in os.environ["DJANGO_ALLOWED_HOSTS"].split(",") if host.strip()
]

CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 60 if env_bool("DJANGO_ENABLE_HSTS", default=False) else 0
SECURE_HSTS_INCLUDE_SUBDOMAINS = env_bool("DJANGO_ENABLE_HSTS", default=False)
SECURE_HSTS_PRELOAD = env_bool("DJANGO_ENABLE_HSTS", default=False)
SECURE_SSL_REDIRECT = env_bool("DJANGO_SECURE_SSL_REDIRECT", default=True)
