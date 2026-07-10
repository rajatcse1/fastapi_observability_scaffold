class EventPublisher:
    """Extension point for Pub/Sub or Kafka publishing."""

    async def publish(self, topic: str, payload: dict[str, object]) -> None:
        return None
