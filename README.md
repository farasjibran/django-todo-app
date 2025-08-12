# Django Todo App

A simple Todo application built with Django.

## Getting Started

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

- Python 3.11

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/django-todo-app.git
   ```
2. Install dependencies using `uv`:
   ```bash
   uv add django djlint
   ```

## Running the application

To run the development server, execute the following command:

```bash
uv run python src/manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`.

## Running migrations

To apply database migrations, run the following command:

```bash
uv run python src/manage.py migrate
```

## Dependencies

- `django>=5.2.5`
- `djlint>=1.36.4`

## Python Version

This project uses Python `3.11`.
