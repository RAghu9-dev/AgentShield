from django.urls import path

from .views import (
    CredentialListCreateView,
    CredentialDetailView,
    CredentialRotationView,
    CredentialStatusView,
)


urlpatterns = [

    path(
        "organizations/<uuid:organization_id>/agents/<uuid:agent_id>/credentials/",
        CredentialListCreateView.as_view(),
        name="credential-list-create"
    ),

    path(
        "organizations/<uuid:organization_id>/agents/<uuid:agent_id>/credentials/<uuid:credential_id>/",
        CredentialDetailView.as_view(),
        name="credential-detail"
    ),

    path(
        "organizations/<uuid:organization_id>/agents/<uuid:agent_id>/credentials/<uuid:credential_id>/rotate/",
        CredentialRotationView.as_view(),
        name="credential-rotate"
    ),

    path(
        "organizations/<uuid:organization_id>/agents/<uuid:agent_id>/credentials/<uuid:credential_id>/status/",
        CredentialStatusView.as_view(),
        name="credential-status"
    ),

]