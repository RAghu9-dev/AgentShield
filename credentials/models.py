import uuid

from django.conf import settings
from django.db import models


class Credential(models.Model):

    class Status(models.TextChoices):
        ACTIVE = "ACTIVE", "Active"
        INACTIVE = "INACTIVE", "Inactive"

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    agent = models.ForeignKey(
        "agents.Agent",
        on_delete=models.CASCADE,
        related_name="credentials"
    )

    name = models.CharField(
        max_length=150
    )

    provider = models.CharField(
        max_length=20,
        choices=[
            ("OPENAI", "OpenAI"),
            ("GEMINI", "Google Gemini"),
            ("ANTHROPIC", "Anthropic"),
            ("CUSTOM", "Custom"),
        ]
    )

    encrypted_secret = models.TextField()

    secret_last_four = models.CharField(
        max_length=4
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE
    )

    expires_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="created_credentials"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["-created_at"]

        indexes = [
            models.Index(
                fields=["agent", "status"],
                name="credential_agent_status_idx"
            )
        ]

    def __str__(self):
        return f"{self.name} ({self.provider})"