<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio FastStream">
  </picture>
  <h1>Papilio FastStream</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Publish and consume events, track progress and coordinate durable delivery with optional PostgreSQL inbox and outbox support.

Choose the broker extra for your producers and consumers. PostgreSQL inbox, outbox and Redis result tracking can be used independently.

## Install from a checkout

Python >=3.11 · Run from the repository root in a virtual environment.

```sh
python -m pip install .
```

## Example

```python
from papilio_faststream.results import Progress

progress = Progress("running", {"completed": 12})
assert progress.meta == {"completed": 12}
```

## Optional features

`cli`, `dishka`, `rabbit`, `rabbit-dishka`, `outbox-postgresql`, `outbox-postgresql-dishka`, `inbox-postgresql`, `inbox-postgresql-dishka`, `results-redis`, `redis`, `redis-dishka`, `nats`, `nats-dishka`, `kafka`, `kafka-dishka`, `confluent`, `confluent-dishka`, `mqtt`, `mqtt-dishka`, `all`

Example installation

```sh
python -m pip install ".[dishka]"
```

## Related packages

[`papilio-taskiq`](https://github.com/PapilioAPI/papilio-taskiq) · [`papilio-celery`](https://github.com/PapilioAPI/papilio-celery) · [`papilio-redis`](https://github.com/PapilioAPI/papilio-redis) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-faststream/issues)
