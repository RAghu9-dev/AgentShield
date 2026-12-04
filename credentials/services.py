from django.utils import timezone
from django.core.exceptions import (
    ObjectDoesNotExist,
    ValidationError,
)

from .models import Credential
from .encryption import decrypt_secret


def get_agent_credential_secret(agent, provider):

    credential = Credential.objects.filter(
        agent=agent,
        provider=provider,
        status=Credential.Status.ACTIVE
    ).filter(
        models_expiry_filter()
    ).order_by(
        "-updated_at"
    ).first()

    if credential is None:
        raise ObjectDoesNotExist(
            "No active credential is available."
        )

    try:
        return decrypt_secret(
            credential.encrypted_secret
        )

    except ValueError as exc:
        raise ValidationError(
            "Unable to retrieve agent credential."
        ) from exc


def models_expiry_filter():
    from django.db.models import Q

    return (
        Q(expires_at__isnull=True)
        | Q(expires_at__gt=timezone.now())
    )