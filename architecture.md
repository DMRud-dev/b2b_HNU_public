# System Architecture

```
            Internet
                │
                ▼
            ┌───────┐
            │ Nginx │
            └───┬───┘
                │
                ▼
         ┌────────────┐
         │  Gunicorn  │
         └─────┬──────┘
               │
               ▼
         ┌────────────┐
         │   Django   │
         └─────┬──────┘
               │
               ▼
        ┌──────────────┐
        │ PostgreSQL   │
        └──────────────┘
```

Containers:

* nginx
* web (Django + Gunicorn)
* db (PostgreSQL)

Docker volumes:

* postgres_data
* static_volume
* media_volume
