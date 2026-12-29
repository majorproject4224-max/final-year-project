"""Same-origin React + API deployment settings."""
import base64
import binascii
import os

# Render generates 32 random bytes as 44 base64 characters. Keep the
# same 256 bits in hex so the production length check can stay unchanged.
if os.getenv("RENDER_EXTERNAL_HOSTNAME") and len(os.getenv("DJANGO_SECRET_KEY", "")) == 44:
    try:
        raw = base64.b64decode(os.environ["DJANGO_SECRET_KEY"], validate=True)
    except (ValueError, binascii.Error):
        raw = b""
    if len(raw) == 32:
        os.environ["DJANGO_SECRET_KEY"] = raw.hex()
    del raw

from .settings import *

ROOT_URLCONF = "config.container_urls"
if os.getenv("RENDER_EXTERNAL_HOSTNAME"):
    CORS_ALLOWED_ORIGINS = ["https://" + os.environ["RENDER_EXTERNAL_HOSTNAME"]]
    WEBSOCKET_ALLOWED_ORIGINS = CSRF_TRUSTED_ORIGINS = CORS_ALLOWED_ORIGINS
