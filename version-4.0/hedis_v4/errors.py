# Hedis v4.0
# errors.py

class HedisError(Exception):
    """Base exception for Hedis."""

    pass


class KeyNotFoundError(HedisError):
    """Raised when a key does not exist."""

    pass


class StorageError(HedisError):
    """Raised when a storage operation fails."""

    pass
