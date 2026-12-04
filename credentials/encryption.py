from cryptography.fernet import Fernet, InvalidToken
from django.conf import settings


def get_fernet():
    key = settings.AGENT_CREDENTIAL_ENCRYPTION_KEY.encode()

    return Fernet(key)


def encrypt_secret(secret: str) -> str:

    if not secret:
        raise ValueError("Credential cannot be empty.")

    encrypted = get_fernet().encrypt(
        secret.encode("utf-8")
    )

    return encrypted.decode("utf-8")


def decrypt_secret(encrypted_secret: str) -> str:

    try:
        decrypted = get_fernet().decrypt(
            encrypted_secret.encode("utf-8")
        )

        return decrypted.decode("utf-8")

    except InvalidToken as exc:
        raise ValueError(
            "Credential decryption failed."
        ) from exc