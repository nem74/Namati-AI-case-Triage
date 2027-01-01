# Allowed dependencies

A new dependency is added here in the same PR that adds it to the project.

## Backend

| Dependency | Purpose |
| --- | --- |
| Django | Web framework, database models and admin |
| djangorestframework | REST API |
| django-environ | Reads settings from environment variables |
| celery[redis] | Background jobs, with Redis as broker and result store |
| psycopg[binary] | Postgres driver |

## Backend development

| Dependency | Purpose |
| --- | --- |
| pytest | Runs the tests |
| pytest-django | Django support for pytest |
| pytest-cov | Test coverage reports |
| ruff | Linting and formatting |
| mypy | Type checking |
| django-stubs | Django types for mypy |
| djangorestframework-stubs | Django REST framework types for mypy |

## Frontend

| Dependency | Purpose |
| --- | --- |
| react | User interface library |
| react-dom | Renders React in the browser |

## Frontend development

| Dependency | Purpose |
| --- | --- |
| vite | Development server and production build |
| @vitejs/plugin-react | React support for Vite |
| typescript | Type checking |
| oxlint | Linting |
| @types/node | Node.js types |
| @types/react | React types |
| @types/react-dom | React DOM types |
