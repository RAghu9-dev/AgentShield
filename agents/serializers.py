from rest_framework import serializers

from .models import Agent


class AgentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Agent

        fields = [
            "id",
            "name",
            "slug",
            "description",
            "agent_type",
            "provider",
            "model_name",
            "version",
            "status",
            "created_by",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "slug",
            "status",
            "created_by",
            "created_at",
            "updated_at",
        ]