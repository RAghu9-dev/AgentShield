from django.shortcuts import render

# Create your views here.
from django.db import transaction
from django.utils.text import slugify

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Organization, Membership
from .serializers import OrganizationSerializer


class OrganizationListCreateView(generics.ListCreateAPIView):

    serializer_class = OrganizationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Organization.objects.filter(
            memberships__user=self.request.user
        ).distinct()

    @transaction.atomic
    def perform_create(self, serializer):

        organization_name = serializer.validated_data["name"]

        base_slug = slugify(organization_name)

        slug = base_slug
        counter = 1

        while Organization.objects.filter(slug=slug).exists():
            slug = f"{base_slug}-{counter}"
            counter += 1

        organization = serializer.save(slug=slug)

        Membership.objects.create(
            organization=organization,
            user=self.request.user,
            role=Membership.Role.OWNER
        )


        