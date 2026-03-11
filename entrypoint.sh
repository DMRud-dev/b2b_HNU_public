#!/bin/sh

echo "Waiting for PostgreSQL..."

while ! pg_isready -h $POSTGRES_HOST -p 5432 -U $POSTGRES_USER -d $POSTGRES_DB; do
  sleep 1
done

echo "PostgreSQL started"

mkdir -p /app/static /app/media
chmod -R 775 /app/static /app/media

python manage.py migrate --noinput
python manage.py collectstatic --noinput

exec gunicorn config.wsgi:application \
    --bind 0.0.0.0:8000 \
    --workers 3 \
    --threads 2 \
    --timeout 120
