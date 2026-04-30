import secrets, base64


def generate_salt(length=16):
    """Generate a random salt."""

    token_bytes = secrets.token_bytes(length)
    base64_encoded = base64.b64encode(token_bytes)
    salt = base64_encoded.decode("utf-8")
    return salt
