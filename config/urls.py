
from django.contrib import admin
from django.urls import path, include

from rest_framework.permissions import AllowAny
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
)
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from accounts.views import CurrentUserView
from config.views import health_check


urlpatterns = [
    path("admin/", admin.site.urls),

    # Core APIs
    path("api/v1/", include("core.urls")),

    # API documentation
    path("api/schema/",SpectacularAPIView.as_view(permission_classes=[AllowAny]), name="schema"),
    path("api/docs/",SpectacularSwaggerView.as_view(url_name="schema"),name="swagger-ui"),

    #  Preserve existing health-check route.

     path("api/v1/auth/",include("accounts.urls")),

    path("api/v1/auth/",include("accounts.auth_urls")),

    path("api/v1/organizations/",include("organizations.urls")),

    path("api/v1/auth/login/",TokenObtainPairView.as_view(),name="token_obtain_pair"),

    path("api/v1/auth/refresh/",TokenRefreshView.as_view(),name="token_refresh"),

    path("api/v1/auth/me/",CurrentUserView.as_view(),name="current-user"),

    path("health/", health_check, name="health-check"),

    path("api/v1/",include("agents.urls")),

    path("api/v1/",include("credentials.urls")
),

]
