# Papilio FastStream architecture

Publish and consume events, track progress and coordinate durable delivery with optional PostgreSQL inbox and outbox support.

## Usage boundary

Choose the broker extra for your producers and consumers. PostgreSQL inbox, outbox and Redis result tracking can be used independently.

## Package boundary

The repository builds `papilio_faststream` from the directory of the same name at the repository root. Start at [the public API](papilio_faststream/__init__.py).

The package groups its public code under `brokers`, `cli`, `inbox`, `middlewares`, `outbox`, `results`.

## Family dependencies

```mermaid
graph LR

    papilio-faststream -. optional .-> papilio-cli
    papilio-faststream -. optional .-> papilio-redis
```

## Import migration

This project owns the `faststream` functionality extracted from `papilio-tasks`. Import it through `papilio_faststream`. [See usage](docs/README.md).

## Router registration

Each broker checks the incoming declarations against both its registered subscriptions and the current additions. It records the new names only after the native broker accepts the router. Including a router does not copy the full registration set.
