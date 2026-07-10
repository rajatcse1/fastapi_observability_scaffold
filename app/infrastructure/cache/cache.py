class Cache:
    """Extension point for Redis-backed caching and idempotency storage."""

    async def get(self, key: str) -> object | None:
        return None

    async def set(self, key: str, value: object, ttl_seconds: int) -> None:
        return None
