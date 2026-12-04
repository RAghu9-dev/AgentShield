from rest_framework.exceptions import PermissionDenied
from rest_framework.generics import get_object_or_404

from organizations.models import Organization, Membership


def get_user_organization(user, organization_id):

    organization = get_object_or_404(
        Organization.objects.filter(
            memberships__user=user
        ).distinct(),
        id=organization_id
    )

    membership = get_object_or_404(
        Membership,
        organization=organization,
        user=user
    )

    return organization, membership


def require_admin(membership):

    if membership.role not in [
        Membership.Role.OWNER,
        Membership.Role.ADMIN,
    ]:
        raise PermissionDenied(
            "Only organization owners and admins can perform this action."
        )