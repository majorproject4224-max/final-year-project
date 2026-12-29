import mimetypes
from django.conf import settings
from django.http import FileResponse, JsonResponse
from django.urls import re_path
from django.views.static import serve
from .urls import urlpatterns as api_routes

dist = settings.PROJECT_ROOT / "dist"
mimetypes.add_type("font/woff2", ".woff2")
mimetypes.add_type("text/javascript", ".js")
mimetypes.add_type("text/css", ".css")


def spa(request):
    return FileResponse((dist / "index.html").open("rb"), content_type="text/html")


urlpatterns = [
    # Frequent platform probes must not exhaust the anonymous API quota.
    re_path(r"^api/health/$", lambda request: JsonResponse({"status": "ok", "service": "connect-ai-api"})),
    re_path(r"^(?P<path>(?:assets|fonts)/.+|[^/]+[.][^/]+)$", serve, {"document_root": dist}),
    re_path(r"^(?!(?:api|ws)(?:/|$)).*$", spa),
    *api_routes,
]
