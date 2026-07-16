import hashlib


def generate_hash(text: str) -> str:
    """
    Generate a SHA-256 hash for node content.
    """

    return hashlib.sha256(
        text.encode("utf-8")
    ).hexdigest()