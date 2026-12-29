<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio FastStream">
  </picture>
  <h1>Papilio FastStream</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

ارسال و مصرف رویداد، پیگیری نتیجه و پشتیبانی اختیاری از Inbox و Outbox مبتنی بر PostgreSQL.

افزونهٔ پیام‌رسان را بر اساس نیاز انتخاب کنید. صندوق ورودی و خروجی PostgreSQL و پیگیری نتیجه در Redis مستقل از هم هستند.

## نصب از کد محلی

پایتون >=3.11 · دستور را از ریشهٔ مخزن در یک محیط مجازی اجرا کنید.

```sh
python -m pip install .
```

## نمونه

```python
from papilio_faststream.results import Progress

progress = Progress("running", {"completed": 12})
assert progress.meta == {"completed": 12}
```

## امکانات اختیاری

`cli`, `dishka`, `rabbit`, `rabbit-dishka`, `outbox-postgresql`, `outbox-postgresql-dishka`, `inbox-postgresql`, `inbox-postgresql-dishka`, `results-redis`, `redis`, `redis-dishka`, `nats`, `nats-dishka`, `kafka`, `kafka-dishka`, `confluent`, `confluent-dishka`, `mqtt`, `mqtt-dishka`, `all`

نمونهٔ نصب

```sh
python -m pip install ".[dishka]"
```

## بسته‌های مرتبط

[`papilio-taskiq`](https://github.com/PapilioAPI/papilio-taskiq) · [`papilio-celery`](https://github.com/PapilioAPI/papilio-celery) · [`papilio-redis`](https://github.com/PapilioAPI/papilio-redis) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-faststream/issues)
