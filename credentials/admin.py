from django.contrib import admin

from .models import Credential


@admin.register(Credential)
class CredentialAdmin(admin.ModelAdmin):

    list_display = [
        "name",
        "agent",
        "provider",
        "secret_last_four",
        "status",
        "created_at",
    ]

    list_filter = [
        "provider",
        "status",
    ]

    search_fields = [
        "name",
        "agent__name",
    ]

    readonly_fields = [
        "id",
        "encrypted_secret",
        "secret_last_four",
        "created_at",
        "updated_at",
    ]

    exclude = [
        "encrypted_secret",
    ]