<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio FastStream">
  </picture>
  <h1>Papilio FastStream</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-faststream/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-faststream/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-faststream?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-faststream/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-faststream/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-faststream/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-faststream/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-faststream/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-faststream/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-faststream/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-faststream/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

ارسال و مصرف رویداد، پیگیری نتیجه و پشتیبانی اختیاری از Inbox و Outbox مبتنی بر PostgreSQL.

افزونهٔ پیام‌رسان را بر اساس نیاز انتخاب کنید. صندوق ورودی و خروجی PostgreSQL و پیگیری نتیجه در Redis مستقل از هم هستند.

## نصب

<div dir="ltr">

```sh
python -m pip install "papilio-faststream[rabbit]"
```

</div>

## نمونهٔ استفاده

نام رویداد و کلید مسیریابی RabbitMQ را یک بار تعریف کنید. فرستنده و دریافت‌کننده از همین تعریف استفاده می‌کنند. در این مرحله اتصالی باز نمی‌شود.

<div dir="ltr">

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

</div>

## امکانات اختیاری

`cli`, `dishka`, `rabbit`, `rabbit-dishka`, `outbox-postgresql`, `outbox-postgresql-dishka`, `inbox-postgresql`, `inbox-postgresql-dishka`, `results-redis`, `redis`, `redis-dishka`, `nats`, `nats-dishka`, `kafka`, `kafka-dishka`, `confluent`, `confluent-dishka`, `mqtt`, `mqtt-dishka`, `all`

<div dir="ltr">

```sh
python -m pip install "papilio-faststream[dishka]"
```

</div>

## راهنماهای کاربردی

- [Build a modular FastStream application](https://github.com/PapilioAPI/papilio-faststream/blob/main/docs/faststream/quickstart.md)
- [Recover failed deliveries and keep database writes consistent](https://github.com/PapilioAPI/papilio-faststream/blob/main/docs/faststream/reliability.md)
- [FastStream results and progress](https://github.com/PapilioAPI/papilio-faststream/blob/main/docs/faststream/results.md)
- [Retry failed events](https://github.com/PapilioAPI/papilio-faststream/blob/main/docs/faststream/retry.md)

## بسته‌های مرتبط

[`papilio-taskiq`](https://github.com/PapilioAPI/papilio-taskiq) · [`papilio-celery`](https://github.com/PapilioAPI/papilio-celery) · [`papilio-redis`](https://github.com/PapilioAPI/papilio-redis) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-faststream/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-faststream/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-faststream/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-faststream/blob/main/SECURITY.md)

</div>
