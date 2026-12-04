from django.shortcuts import render

# Create your views here.
from django.db import transaction
from django.shortcuts import get_object_or_404
from django.utils.text import slugify

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status

from .models import Agent
from .serializers import AgentSerializer
from .permissions import (
    get_user_organization,
    require_admin,
)


class AgentListCreateView(generics.ListCreateAPIView):

    serializer_class = AgentSerializer
    permission_classes = [IsAuthenticated]

    def get_organization_and_membership(self):
        return get_user_organization(
            self.request.user,
            self.kwargs["organization_id"]
        )

    def get_queryset(self):

        organization, membership = (
            self.get_organization_and_membership()
        )

        return Agent.objects.filter(
            organization=organization
        ).select_related(
            "organization",
            "created_by"
        )

    @transaction.atomic
    def perform_create(self, serializer):

        organization, membership = (
            self.get_organization_and_membership()
        )

        require_admin(membership)

        base_slug = slugify(
            serializer.validated_data["name"]
        )

        slug = base_slug
        counter = 1

        while Agent.objects.filter(
            organization=organization,
            slug=slug
        ).exists():

            slug = f"{base_slug}-{counter}"
            counter += 1

        serializer.save(
            organization=organization,
            created_by=self.request.user,
            slug=slug,
            status=Agent.Status.DRAFT
        )


class AgentDetailView(generics.RetrieveUpdateAPIView):

    serializer_class = AgentSerializer
    permission_classes = [IsAuthenticated]

    lookup_url_kwarg = "agent_id"

    def get_organization_and_membership(self):

        return get_user_organization(
            self.request.user,
            self.kwargs["organization_id"]
        )

    def get_queryset(self):

        organization, membership = (
            self.get_organization_and_membership()
        )

        return Agent.objects.filter(
            organization=organization
        )

    def update(self, request, *args, **kwargs):

        organization, membership = (
            self.get_organization_and_membership()
        )

        require_admin(membership)

        return super().update(request, *args, **kwargs)


class AgentLifecycleView(APIView):

    permission_classes = [IsAuthenticated]

    TRANSITIONS = {
        Agent.Status.DRAFT: {
            "activate": Agent.Status.ACTIVE,
            "archive": Agent.Status.ARCHIVED,
        },

        Agent.Status.ACTIVE: {
            "pause": Agent.Status.PAUSED,
            "archive": Agent.Status.ARCHIVED,
        },

        Agent.Status.PAUSED: {
            "activate": Agent.Status.ACTIVE,
            "archive": Agent.Status.ARCHIVED,
        },

        Agent.Status.ARCHIVED: {},
    }

    def post(self, request, organization_id, agent_id):

        organization, membership = (
            get_user_organization(
                request.user,
                organization_id
            )
        )

        require_admin(membership)

        agent = get_object_or_404(
            Agent,
            id=agent_id,
            organization=organization
        )

        action = request.data.get("action")

        allowed_transitions = self.TRANSITIONS.get(
            agent.status,
            {}
        )

        new_status = allowed_transitions.get(action)

        if not new_status:

            return Response(
                {
                    "error": "Invalid lifecycle action.",
                    "current_status": agent.status,
                    "requested_action": action,
                    "allowed_actions": list(
                        allowed_transitions.keys()
                    ),
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        previous_status = agent.status
        agent.status = new_status

        agent.save(update_fields=[
            "status",
            "updated_at"
        ])

        return Response(
            {
                "message": "Agent lifecycle updated successfully.",
                "agent_id": str(agent.id),
                "name": agent.name,
                "previous_status": previous_status,
                "status": agent.status,
            },
            status=status.HTTP_200_OK
        )