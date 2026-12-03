
from django.contrib import admin
from django.urls import path, include

from rest_framework.permissions import AllowAny
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
)


urlpatterns = [
    path("admin/", admin.site.urls),

    # Core APIs
    path("api/v1/", include("core.urls")),

    # API documentation
    path(
        "api/schema/",
        SpectacularAPIView.as_view(
            permission_classes=[AllowAny]
        ),
        name="schema"
    ),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(
            url_name="schema"
        ),
        name="swagger-ui"
    ),
]
