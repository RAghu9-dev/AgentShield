from agents.models import Agent
from agents.permissions import (
    get_user_organization,
    require_admin,
)


def get_authorized_agent(
    user,
    organization_id,
    agent_id
):

    organization, membership = get_user_organization(
        user,
        organization_id
    )

    require_admin(membership)

    agent = Agent.objects.filter(
        id=agent_id,
        organization=organization
    ).first()

    if agent is None:
        from django.http import Http404
        raise Http404("Agent not found.")

    return agent