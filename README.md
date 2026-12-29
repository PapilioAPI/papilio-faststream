<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio FastStream">
  </picture>
  <h1>Papilio FastStream</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-faststream/blob/main/CHANGELOG.md"><img alt="Repository version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-2458B8"></a>
    <a href="https://pypi.org/project/papilio-faststream/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-faststream?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-faststream/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-faststream/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-faststream/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-faststream/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-faststream/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-faststream/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-faststream/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-faststream/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Publish and consume events, track progress and coordinate durable delivery with optional PostgreSQL inbox and outbox support.

Choose the broker extra for your producers and consumers. PostgreSQL inbox, outbox and Redis result tracking can be used independently.

## Installation

```sh
python -m pip install "papilio-faststream[rabbit]"
```

## Quickstart

Declare the event and the RabbitMQ routing key once. Both the producer and subscriber import this declaration. No broker connection is opened yet.

```python
from pydantic import BaseModel

from papilio_faststream.brokers.rabbit import RabbitEvent


class OrderPlaced(BaseModel):
    order_id: str


order_placed = RabbitEvent(
    OrderPlaced,
    name="orders.placed",
    exchange="papilio.orders",
    routing_key="placed",
)
```

## Optional features

`cli`, `dishka`, `rabbit`, `rabbit-dishka`, `outbox-postgresql`, `outbox-postgresql-dishka`, `inbox-postgresql`, `inbox-postgresql-dishka`, `results-redis`, `redis`, `redis-dishka`, `nats`, `nats-dishka`, `kafka`, `kafka-dishka`, `confluent`, `confluent-dishka`, `mqtt`, `mqtt-dishka`, `all`

```sh
python -m pip install "papilio-faststream[dishka]"
```

## Guides

- [Build a modular FastStream application](https://github.com/PapilioAPI/papilio-faststream/blob/main/docs/faststream/quickstart.md)
- [Recover failed deliveries and keep database writes consistent](https://github.com/PapilioAPI/papilio-faststream/blob/main/docs/faststream/reliability.md)
- [FastStream results and progress](https://github.com/PapilioAPI/papilio-faststream/blob/main/docs/faststream/results.md)
- [Retry failed events](https://github.com/PapilioAPI/papilio-faststream/blob/main/docs/faststream/retry.md)

## Related packages

[`papilio-taskiq`](https://github.com/PapilioAPI/papilio-taskiq) · [`papilio-celery`](https://github.com/PapilioAPI/papilio-celery) · [`papilio-redis`](https://github.com/PapilioAPI/papilio-redis) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-faststream/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-faststream/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-faststream/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-faststream/blob/main/SECURITY.md)
