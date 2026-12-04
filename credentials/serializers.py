from rest_framework import serializers

from .models import Credential


class CredentialSerializer(serializers.ModelSerializer):

    secret = serializers.CharField(
        write_only=True,
        required=True,
        trim_whitespace=False
    )

    class Meta:
        model = Credential

        fields = [
            "id",
            "name",
            "provider",
            "secret",
            "secret_last_four",
            "status",
            "expires_at",
            "created_by",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "secret_last_four",
            "status",
            "created_by",
            "created_at",
            "updated_at",
        ]

    def validate_secret(self, value):

        if not value.strip():
            raise serializers.ValidationError(
                "Credential cannot be empty."
            )

        return value

    def validate(self, attrs):

        agent = self.context.get("agent")

        if agent and attrs.get("provider") != agent.provider:
            raise serializers.ValidationError({
                "provider": "Credential provider must match the agent provider."
            })

        return attrs

    def create(self, validated_data):

        from .encryption import encrypt_secret

        secret = validated_data.pop("secret")

        credential = Credential.objects.create(
            **validated_data,
            encrypted_secret=encrypt_secret(secret),
            secret_last_four=secret[-4:],
        )

        return credential


class CredentialRotationSerializer(serializers.Serializer):

    secret = serializers.CharField(
        write_only=True,
        trim_whitespace=False
    )

    def validate_secret(self, value):

        if not value.strip():
            raise serializers.ValidationError(
                "Credential cannot be empty."
            )

        return value