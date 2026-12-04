from django.contrib import admin

from .models import Agent


@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):

    list_display = [
        "name",
        "organization",
        "agent_type",
        "provider",
        "status",
        "version",
        "created_at",
    ]

    list_filter = [
        "status",
        "agent_type",
        "provider",
    ]

    search_fields = [
        "name",
        "slug",
        "organization__name",
    ]

    readonly_fields = [
        "id",
        "created_at",
        "updated_at",
    ]