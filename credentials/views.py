from django.shortcuts import render

# Create your views here.
from django.db import transaction
from django.shortcuts import get_object_or_404

from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Credential
from .serializers import (
    CredentialSerializer,
    CredentialRotationSerializer,
)

from .permissions import get_authorized_agent
from .encryption import encrypt_secret


class CredentialListCreateView(
    generics.ListCreateAPIView
):

    serializer_class = CredentialSerializer
    permission_classes = [IsAuthenticated]

    def get_agent(self):

        return get_authorized_agent(
            self.request.user,
            self.kwargs["organization_id"],
            self.kwargs["agent_id"]
        )

    def get_queryset(self):

        agent = self.get_agent()

        return Credential.objects.filter(
            agent=agent
        )

    def get_serializer_context(self):

        context = super().get_serializer_context()
        context["agent"] = self.get_agent()

        return context

    @transaction.atomic
    def perform_create(self, serializer):

        agent = self.get_agent()

        serializer.save(
            agent=agent,
            created_by=self.request.user
        )


class CredentialDetailView(
    generics.RetrieveDestroyAPIView
):

    serializer_class = CredentialSerializer
    permission_classes = [IsAuthenticated]

    lookup_url_kwarg = "credential_id"

    def get_agent(self):

        return get_authorized_agent(
            self.request.user,
            self.kwargs["organization_id"],
            self.kwargs["agent_id"]
        )

    def get_queryset(self):

        return Credential.objects.filter(
            agent=self.get_agent()
        )


class CredentialRotationView(APIView):

    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(
        self,
        request,
        organization_id,
        agent_id,
        credential_id
    ):

        agent = get_authorized_agent(
            request.user,
            organization_id,
            agent_id
        )

        credential = get_object_or_404(
            Credential.objects.select_for_update(),
            id=credential_id,
            agent=agent
        )

        serializer = CredentialRotationSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        new_secret = serializer.validated_data["secret"]

        credential.encrypted_secret = encrypt_secret(
            new_secret
        )

        credential.secret_last_four = new_secret[-4:]

        credential.save(update_fields=[
            "encrypted_secret",
            "secret_last_four",
            "updated_at",
        ])

        return Response(
            {
                "message": "Credential rotated successfully.",
                "credential_id": str(credential.id),
                "secret_last_four": credential.secret_last_four,
            },
            status=status.HTTP_200_OK
        )


class CredentialStatusView(APIView):

    permission_classes = [IsAuthenticated]

    def post(
        self,
        request,
        organization_id,
        agent_id,
        credential_id
    ):

        agent = get_authorized_agent(
            request.user,
            organization_id,
            agent_id
        )

        credential = get_object_or_404(
            Credential,
            id=credential_id,
            agent=agent
        )

        action = request.data.get("action")

        if action == "activate":
            new_status = Credential.Status.ACTIVE

        elif action == "deactivate":
            new_status = Credential.Status.INACTIVE

        else:
            return Response(
                {
                    "error": "Invalid action.",
                    "allowed_actions": [
                        "activate",
                        "deactivate"
                    ]
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        if credential.status == new_status:

            return Response(
                {
                    "message": "Credential already has this status.",
                    "status": credential.status
                },
                status=status.HTTP_200_OK
            )

        credential.status = new_status

        credential.save(update_fields=[
            "status",
            "updated_at",
        ])

        return Response(
            {
                "message": "Credential status updated.",
                "credential_id": str(credential.id),
                "status": credential.status,
            },
            status=status.HTTP_200_OK
        )