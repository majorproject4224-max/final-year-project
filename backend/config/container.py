"""Same-origin React + API deployment settings."""
from .settings import *

ROOT_URLCONF = "config.container_urls"
if os.getenv("RENDER_EXTERNAL_HOSTNAME"):
    CORS_ALLOWED_ORIGINS = ["https://" + os.environ["RENDER_EXTERNAL_HOSTNAME"]]
    WEBSOCKET_ALLOWED_ORIGINS = CSRF_TRUSTED_ORIGINS = CORS_ALLOWED_ORIGINS
