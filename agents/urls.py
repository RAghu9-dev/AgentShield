from django.urls import path

from .views import (
    AgentListCreateView,
    AgentDetailView,
    AgentLifecycleView,
)

urlpatterns = [

    path(
        "organizations/<uuid:organization_id>/agents/",
        AgentListCreateView.as_view(),
        name="agent-list-create"
    ),

    path(
        "organizations/<uuid:organization_id>/agents/<uuid:agent_id>/",
        AgentDetailView.as_view(),
        name="agent-detail"
    ),

    path(
        "organizations/<uuid:organization_id>/agents/<uuid:agent_id>/lifecycle/",
        AgentLifecycleView.as_view(),
        name="agent-lifecycle"
    ),

]