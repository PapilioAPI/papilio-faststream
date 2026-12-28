# Papilio FastStream guide

Publish and consume events, track progress and coordinate durable delivery with optional PostgreSQL inbox and outbox support.

```python
from papilio_faststream.results import Progress

progress = Progress("running", {"completed": 12})
assert progress.meta == {"completed": 12}
```

## Guides

- [Build a modular FastStream application](faststream/quickstart.md)
- [Recover failed deliveries and keep database writes consistent](faststream/reliability.md)
- [FastStream results and progress](faststream/results.md)
- [Retry failed events](faststream/retry.md)

## Optional dependencies

- `cli` — `faststream[cli]>=0.7.9,<0.8`, `papilio-cli==0.1.0.dev0`
- `dishka` — `dishka>=1.10.1,<2`, `dishka-faststream>=0.7.1,<0.8`
- `rabbit` — `faststream[rabbit]>=0.7.9,<0.8`
- `rabbit-dishka` — `papilio-faststream[rabbit]`, `dishka>=1.10.1,<2`
- `outbox-postgresql` — `faststream-outbox[asyncpg]>=0.21,<0.22`
- `outbox-postgresql-dishka` — `papilio-faststream[outbox-postgresql]`, `dishka>=1.10.1,<2`
- `inbox-postgresql` — `sqlalchemy-inbox>=0.2,<0.3`
- `inbox-postgresql-dishka` — `papilio-faststream[inbox-postgresql]`, `dishka>=1.10.1,<2`
- `results-redis` — `papilio-redis[models]==0.1.0.dev0`
- `redis` — `faststream[redis]>=0.7.9,<0.8`
- `redis-dishka` — `papilio-faststream[redis]`, `dishka>=1.10.1,<2`
- `nats` — `faststream[nats]>=0.7.9,<0.8`
- `nats-dishka` — `papilio-faststream[nats]`, `dishka>=1.10.1,<2`
- `kafka` — `faststream[kafka]>=0.7.9,<0.8`
- `kafka-dishka` — `papilio-faststream[kafka]`, `dishka>=1.10.1,<2`
- `confluent` — `faststream[confluent]>=0.7.9,<0.8`
- `confluent-dishka` — `papilio-faststream[confluent]`, `dishka>=1.10.1,<2`
- `mqtt` — `faststream[mqtt]>=0.7.9,<0.8`, `zmqtt>=0.2.4,<0.3`
- `mqtt-dishka` — `papilio-faststream[mqtt]`, `dishka>=1.10.1,<2`
- `all` — `papilio-faststream[cli,rabbit,redis,nats,kafka,confluent,mqtt,results-redis]`

## Commands

- `papilio-faststream` → `papilio_faststream.cli._main:main`
