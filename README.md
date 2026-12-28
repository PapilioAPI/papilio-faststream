<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio FastStream">
  </picture>
  <h1>Papilio FastStream</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Publish and consume events, track progress and coordinate durable delivery with optional PostgreSQL inbox and outbox support.

Choose the broker extra for your producers and consumers. PostgreSQL inbox, outbox and Redis result tracking can be used independently.

## Install from source

Development build • Python >=3.11. Run in a virtual environment from the repository root.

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

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-faststream/issues)
