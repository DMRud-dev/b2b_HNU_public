# B2B TradeBay

B2B TradeBay is a modern backend-driven e-commerce platform built with Django and deployed using Docker.
The project demonstrates a production-ready architecture with containerization, reverse proxy, and PostgreSQL database.

## 🚀 Tech Stack

* Python 3
* Django
* PostgreSQL
* Docker
* Docker Compose
* Nginx
* Gunicorn

## 🏗 Architecture

User requests are processed through Nginx and passed to the Django application running via Gunicorn inside Docker containers.

```
Client (Browser)
        ↓
      Nginx
        ↓
     Gunicorn
        ↓
      Django
        ↓
   PostgreSQL
```

## 📦 Project Structure

```
b2b_trade_bay/
│
├── config/             # Django project settings
├── catalog/            # Product catalog app
├── users/              # Authentication and users
├── baners/             # Homepage banners
│
├── nginx/              # Nginx configuration
│   └── default.conf
│
├── Dockerfile
├── docker-compose.yml
├── entrypoint.sh
├── requirements.txt
│
├── static/             # Collected static files
├── media/              # Uploaded media files
│
└── README.md
```

## ⚙️ Environment Variables

Create a `.env` file based on `.env.example`.

Example:

```
DEBUG=True

POSTGRES_DB=tradebay
POSTGRES_USER=tradebay_user
POSTGRES_PASSWORD=password
POSTGRES_HOST=db
POSTGRES_PORT=5432

DJANGO_SECRET_KEY=your_secret_key
```

## ▶️ Run Project

Build and start containers:

```
docker compose up --build
```

Run migrations:

```
docker compose exec web python manage.py migrate
```

Create superuser:

```
docker compose exec web python manage.py createsuperuser
```

Collect static files:

```
docker compose exec web python manage.py collectstatic
```

## 🌐 Access

Application will be available at:

```
http://localhost
```

## 📚 Educational Purpose

This project was developed as part of a university coursework project to demonstrate:

* backend development with Django
* containerized deployment
* PostgreSQL database integration
* production-like architecture

## 👨‍💻 Author

Dmytro Rudychuk KIC-23-1 
2026