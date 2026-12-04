# Create your models here.
import uuid

from django.conf import settings
from django.db import models


class Agent(models.Model):

    class AgentType(models.TextChoices):
        LLM = "LLM", "Large Language Model"
        WORKFLOW = "WORKFLOW", "Workflow"
        TOOL = "TOOL", "Tool"

    class Provider(models.TextChoices):
        OPENAI = "OPENAI", "OpenAI"
        GEMINI = "GEMINI", "Google Gemini"
        ANTHROPIC = "ANTHROPIC", "Anthropic"
        CUSTOM = "CUSTOM", "Custom"

    class Status(models.TextChoices):
        DRAFT = "DRAFT", "Draft"
        ACTIVE = "ACTIVE", "Active"
        PAUSED = "PAUSED", "Paused"
        ARCHIVED = "ARCHIVED", "Archived"

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    organization = models.ForeignKey(
        "organizations.Organization",
        on_delete=models.CASCADE,
        related_name="agents"
    )

    name = models.CharField(
        max_length=255
    )

    slug = models.SlugField(
        max_length=255
    )

    description = models.TextField(
        blank=True
    )

    agent_type = models.CharField(
        max_length=20,
        choices=AgentType.choices
    )

    provider = models.CharField(
        max_length=20,
        choices=Provider.choices
    )

    model_name = models.CharField(
        max_length=150,
        blank=True
    )

    version = models.CharField(
        max_length=30,
        default="1.0.0"
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="created_agents"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["-created_at"]

        constraints = [
            models.UniqueConstraint(
                fields=["organization", "slug"],
                name="unique_agent_slug_per_organization"
            )
        ]

        indexes = [
            models.Index(
                fields=["organization", "status"],
                name="agent_org_status_idx"
            )
        ]

    def __str__(self):
        return f"{self.name} ({self.status})"