
from django.db import connection
from django.utils import timezone

from rest_framework.decorators import (
    api_view,
    permission_classes
)
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status


@api_view(["GET"])
@permission_classes([AllowAny])
def health_check(request):

    database_status = "connected"

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()

    except Exception:
        database_status = "disconnected"

    is_healthy = database_status == "connected"

    return Response(
        {
            "application": "AgentShield",
            "status": "healthy" if is_healthy else "unhealthy",
            "database": database_status,
            "timestamp": timezone.now().isoformat(),
        },
        status=(
            status.HTTP_200_OK
            if is_healthy
            else status.HTTP_503_SERVICE_UNAVAILABLE
        )
    )

