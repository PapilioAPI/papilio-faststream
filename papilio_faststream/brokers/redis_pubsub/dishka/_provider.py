from collections.abc import AsyncGenerator

try:
    from dishka import Provider, Scope
except ModuleNotFoundError as error:
    if error.name != "dishka":
        raise
    raise ModuleNotFoundError(
        "Install papilio-faststream[redis-dishka] to use these providers.",
        name=error.name,
    ) from error

from .. import RedisPubSubApp, RedisPubSubProducer


class RedisPubSubProducerProvider(Provider):
    def __init__(self, app: RedisPubSubApp) -> None:
        super().__init__()
        self._app = app
        self.provide(self._producer, scope=Scope.APP)

    async def _producer(self) -> AsyncGenerator[RedisPubSubProducer, None]:
        async with self._app.producer() as producer:
            yield producer
