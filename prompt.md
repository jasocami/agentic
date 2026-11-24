# Goal

As a Senior Software engineer create a **structured documentation guide for AI agents, specifically for Claude Code**. The guide must also be readable by a human, so it works as a standalone developer handbook.

The guide is a compilation of **senior developer knowledge** about how to build from scratch and maintain an application, covering:

- Frontend
- Backend
- Docker
- Folder structure
- Naming conventions
- Security
- Infrastructure

Each category contains both **conventions** (what to do and why) and **code knowledge** (how the developer actually does things in code: code snippets and technical details). See section 4.

The guide lives in the user's home directory, inside `~/.claude/`, so that Claude Code loads it as persistent knowledge across projects. I need you to improve it.

## Markdown

Inside a .md file, never break a line inside the same item. Every paragraph, bullet, numbered item, heading, blockquote and table row must be one continuous line, however long it gets. Never wrap at a fixed width, never split a sentence across lines, and never start a continuation line with spaces. Use a new line only to start a new item (blank line between paragraphs, one line per list item). Code blocks and text where the line breaks are the content (poems, addresses) are the only exceptions.

## 1. Terminology (read first, avoid mixing names)

These names are used consistently throughout the prompt and the generated guide.

| Term | Meaning |
| -- | -- |
| **Documentation** | The project documentation stored under `docs/`. Whenever a new feature or a code change is relevant enough, `docs/` must be updated too. |
| **backend/applications** | Where Django applications are stored and created, under the `apps/` folder, together with related items such as constants and tests. |
| **backend/base models** | The abstract/base Django models used to extend other models and avoid boilerplate. |
| **backend/configuration** | `settings.py` and any other configuration files. |
| **virtualenv** | Everything related to the host environment and the environment inside the Docker image (Python version and dependency management). |

## 2. Output Structure

### 2.1 Location and main file

- The main file is **`~/.claude/CLAUDE.md`**.
- All categories live inside **`~/.claude/knowledge/`**, to keep `~/.claude/` organized.
- `CLAUDE.md` is the single entry point: it contains a short introduction, a short "how to use this guide" section, and a **reference to every category file** so Claude Code loads the knowledge from them (for example with `@knowledge/<folder>/<file>.md` imports).
- It must stay short. It indexes the knowledge, it does not contain it.

### 2.2 Categories

- Each category lives in **its own folder** inside `knowledge/`.
- Each folder contains one or more Markdown files.
- Every file must be referenced from `CLAUDE.md`.

| Category | Folder name |
|--|--|
| Project structure | `project_structure` |
| Virtualenv | `virtualenv` |
| Docker | `docker` |
| Documentation | `documentation` |
| Databases | `data_bases` |
| Backend | `backend` |
| Frontend | `frontend` |

Expected layout:

```
~/.claude/
├── CLAUDE.md
└── knowledge/
    ├── project_structure/
    ├── virtualenv/
    ├── docker/
    ├── documentation/
    ├── data_bases/
    ├── backend/
    └── frontend/
```

### 2.3 Rules for splitting and organizing

1. If a category is too long for a single file, split it into several files **by topic** (for example one file per subsection).
2. **No duplicated information** between files. If two topics overlap, keep the content in one place and reference it from the other.
3. **No contradictory information.** If a rule has an exception, state the exception next to the rule.
4. Use clear, predictable file names (for example `knowledge/backend/linter.md`, `knowledge/backend/best_practices.md`).

### 2.4 Applicability of categories

Not every project needs every category. The guide must make this explicit, and `CLAUDE.md` must explain **how to decide which categories apply**:

| Project type | Categories to use |
|--|--|
| Backend only | Everything except `frontend` |
| Frontend only | Everything except `backend` (and `data_bases` if there is no database) |
| Full stack | All categories |
| Neither (scripts, tooling, libraries) | Only the categories that are actually relevant |

Rule: **only load categories that are relevant to the project.** Irrelevant categories must not be referenced, so they do not consume context.

## 3. Writing Requirements for Every File
- Written for two audiences: AI agents (precise, unambiguous, actionable) and humans (clear, well explained).
- Prefer **rules + short rationale + minimal code example** over long prose.
- Use imperative, testable statements ("Use `snake_case` for files") instead of vague advice ("Try to keep names consistent").
- Mark rules by strength when useful: **MUST**, **SHOULD**, **AVOID**, **NEVER**.
- Include correct and incorrect examples (do/don't) where it prevents mistakes.
- Do not include secrets, real credentials, or personal data in examples.
- English only.

# Guide knowledge

## Project structure
Frontend, backend, infrastructure, generic scripts and other must be in different folders. For this example we will name this project `jasocami`:

```
jasocami/
├── README.md
├── CHANGELOG.md
├── VERSION.md
├── .gitignore
├── backend/ -> Backend app
├── frontend/ -> Frontend app
├── infra/ -> infrastructure files and settings
├── scripts/ -> Scripts like .sh, .py that do not belong to a particular app
├── data/ -> files from smtp service image
└── Makefile -> make commands
```

### Virtualenv (UV)
Any library must be installed inside the docker image, never in host. If the AI agent needs to execute something out of the docker image it will activate a virtualenv with UV.
If any library or app is not installed in host and is really necessary, the agent must ask express permission to the user to install it.

UV in host is centralized under `$HOME/.uv-venvs` folder. In `$HOME/.bashrc` has a function to activate them `uv-activate()` used as `uv-activate <env_name>`.

The name of the UV venv must be the agent name. Example:

```bash
# Create
uv venv "$UV_VENVS_ROOT/claude_env" --python 3.12
# Activate
uv-activate claude_env
# Deactivate
deactivate
# Delete / remove
rm -rf "$UV_VENVS_ROOT/claude_env"
```

## Infrastructure
Under the `infra/` folder we have anything about infrastructure and DevOps tools, except for `Dockerfile`. This file is under each service like `backend/` and `frontend/`. `infra/` folder will contain `docker-compose.yml` with all the services and configurations that this file might have.
Any configuration for the structure like init SQL, aliases for `Makefile`, specific `.env` files that do not have a folder like smtp or other will be here.

## Docker
Inside of `backend/` they might exist more than one `Dockerfile`. For the proper backend and for other services like `Celery` that could be named `Dockerfile.celery`.
Inside of `frontend/` will exist `Dockerfile` to run the app.

## Docker compose

Inside of `infra/` the compose file will be saved with all the services needed. Docker compose versión 3

### Services

The services that the compose will have are:

| Service name | Image |
|---|---|
| db | `postgres` |
| backend | Build from `Dockerfile` in `backend/` |
| celery | Build from `Dockerfile.celery` in `backend/` |
| redis | `redis` |
| web | Build from `Dockerfile` in `frontend/` |
| pgadmin | `dpage/pgadmin4` |
| smtp | `axllent/mailpit` |
| dozzle | `amir20/dozzle` |
| whoami | `traefik/whoami` |

#### db

- Postgres latest
- Inside of infra folder must contain the env file with the variables `infra/db.env`
- Port `5432` and expose
- Contains a `health_check`
- Custom volume
- Init cfg

Snippet extraction:

```yaml
command:
      - "--pgaudit.log=ddl"
    restart: always
    environment:
      - POSTGRES_EXTENSIONS=pg_audit
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=postgres
      - POSTGRES_DB=postgres
    expose:
      - "5432:5432"
    ports:
      - "5432:5432"
    healthcheck:
      test: [ "CMD", "pg_isready", "-U", "postgres" ]
      interval: 10s
      start_period: 20s
      start_interval: 1s
      timeout: 1s
    configs:
      - source: init.sql
        target: /docker-entrypoint-initdb.d/createdb.sql
    volumes:
      - db-data:/var/lib/postgresql/data
```

#### backend

- Builded from `Dockerfile` in `backend/`
- Port `8000`
- Contains `health_check` for `db` and `smtp`
- Builded with `Django`

Snippet extraction:

```yaml
app:
    depends_on:
      smtp:
        condition: service_started
        required: true
      db:
        condition: service_healthy
        required: true
    build:
      context: ../backend/
      dockerfile: Dockerfile
      args:
        - HTTP_PROXY
      network: host
    restart: no
    expose:
      - "8000"
    ports:
      - "8000:8000"
    env_file:
      - ../backend/.env
    environment: 
      - DJANGO_DEVELOPMENT="${DJANGO_DEVELOPMENT:-true}"
      - EMAIL_URL=${EMAIL_URL:-smtp://smtp:1025}
      - PYTHONDONTWRITEBYTECODE=1
```

#### redis

Celery needs a memory database and `redis` is the choice exposed with port `6379`. When Backend needs a cache memory, redis will be the choice.

It has a custom volume called `redis_data`.

Snippet extraction:

```yaml
redis:
    image: redis:latest
    expose:
      - "6379"
    ports:
      - "6379:6379"
    command: [ "redis-server", "--appendonly", "yes" ]
    healthcheck:
      test: [ "CMD", "redis-cli", "ping" ]
      interval: 5s
      start_period: 10s
      start_interval: 1s
      timeout: 1s
    volumes:
      - redis_data:/data
```

#### celery

For async tasks, Celery is the choice and it connects very well with django.

```yaml
celery:
    build:
      context: ../backend
      dockerfile: Dockerfile.celery
    restart: no
    user: celery
    env_file:
      - ../backend/.env
    command: celery -A init worker -l info
    #    command: celery -A ${APP_NAME} worker -l DEBUG
    working_dir: /app
    healthcheck:
      test: [ "CMD", "celery", "-A", "init", "inspect", "ping" ]
      interval: 10s
      timeout: 5s
      retries: 5
      start_period: 10s
    depends_on:
      redis:
        condition: service_healthy
        required: true
      db:
        condition: service_healthy
        required: true
```

#### frontend

Builded with the latest node LTS and `pnpm` for package management

- Builded from `Dockerfile` in `frontend/`
- Port `8080`
- Contains `health_check` for `db` and `smtp`
- Builded with `npm`
- Custom volume called `node_modules`

Snippet extraction:

```yaml
web:
    restart: no
    build:
      context: ../frontend/
      dockerfile: Dockerfile
      args:
        - HTTP_PROXY
        # - NODE_VERSION=22-bookworm
      network: host
    env_file: &web-env_file
      - ../frontend/.env
    ports:
      - "8080:8080"
    volumes:
      - type: bind
        source: ../frontend/
        target: /app/
      - node_modules:/app/node_modules/
```

#### pgadmin

UI admin for the PostgreSQL database.

- Custom volume `db-admin`

Snippet extraction:

```yaml
pgadmin:
    image: dpage/pgadmin4
    restart: always
    ports:
      - "5050:80"
    links:
      - db:postgres
    environment:
      PGADMIN_DEFAULT_EMAIL: admin@example.com
      PGADMIN_DEFAULT_PASSWORD: admin
    env_file:
      - .pgadmin.env
    volumes:
      - db-admin:/var/lib/pgadmin
    profiles: [dev]
    depends_on:
      db:
        condition: service_healthy
        required: true
```

#### smtp

In local development email service is a service in docker and all the application will be connected to it.

It has a custom volume saved in the main folder called `data/` with a database `mailpit.db`

Snippet extraction:

```yaml
mailpit:
    image: axllent/mailpit
    restart: unless-stopped
    ports:
      - ${SMTP_PORT:-1025}:1025
    environment:
      - MP_MAX_MESSAGES=5000
      - MP_DATA_FILE=/data/mailpit.db
      - MP_SMTP_AUTH_ACCEPT_ANY=1
      - MP_SMTP_AUTH_ALLOW_INSECURE=1
    volumes:
      - type: bind
        source: ../${SMTP_DATA_DIR:-data/}mail/
        target: /data/
        read_only: false
```

#### dozzle

Add a simple log docker viewer for development

Snippet extraction:

```yaml
dozzle:
    image: amir20/dozzle
    restart: unless-stopped
    ports:
      - "8500:8080"
    volumes:
      - type: bind
        source: /var/run/docker.sock
        target: /var/run/docker.sock
        read_only: true
    profiles: [dev]
```

#### whoami

Add a service viewer for development.

Snippet extraction:

```yaml
whoami:
    image: traefik/whoami
    command:
      - "-verbose"
    profiles: [dev]
    environment:
      - COMPOSE_PROJECT_NAME
    restart: unless-stopped
```

### Init config:

Initial configurations for the docker services inside the compose file.

```yaml
configs:
  init.sql:
    content: |
      CREATE USER dev WITH PASSWORD 'dev';
      CREATE DATABASE dev OWNER dev LOCALE 'en_US.utf8' ENCODING 'UTF8';
      GRANT ALL PRIVILEGES ON DATABASE dev TO dev;
```

### Volumes:

Custom volumes for the compose services to work.

```yaml
volumes:
    db-data:
    db-admin:
    node_modules:
    redis_data:
```

### Variables

Variables for each service are in their own `.env`. For the first time the project is starting, and if the file does not exist, a copy needs to be taken from their corresponding `*.env.example`. For example: copy `backend/.env.example` to `backend/.env`.
The `*.env.example` file is the base for the list of environment variables to copy on new deployments, this file must be updated all the time.

| Service  | Location .env      | Location .env.example      |
|----------|--------------------|----------------------------|
| db       | infra/.db.env      | infra/.db.env.example      |
| backend  | backend/.env       | backend/.env.example       |
| frontend | frontend/.env      | frontend/.env.example      |
| pgadmin  | infra/.pgadmin.env | infra/.pgadmin.env.example |
|          |                    |                            |

## Project documentation

Inside the proper project there can be a folder called `docs/` with all the documentation project specific. Divided by topic as folder or what is best depending on how to organize it.

Its important that  everything that is relevant, very important for the functionality of the project, a documentation must be created related to it for any developer with any knowledge.

If any code is changed and it affects to any documentation created, it must be updated.

## Database

Database is in PostgreSQL.

## Backend

All backend is under `backend/` folder build with the latest `Django` and `Django rest framework` (DRF).

Its important to use the Django ORM and DRF framework to get the most of it and do not re-invent something that it's already invented or exists in the frameworks.

### Linter

Backend code is reviewed my the `ruff` linter.

### Technologies

- Django as a framework
- Django rest framework as a REST API framework
- ruff for lint
- pytest for testing
- Faker for generate objects if it helps pytest

### Good practices

### Backend apps

Django applications are under the folder `apps/`.

Each application name must be if possible in plural. Under each application there will be a base structure that can be alterated depending on the focus of it.

For this example I will use the name `notifications`.

Basic Django app structure:

```
notifications/
├── views.py
├── urls.py
├── serializers.py
├── models.py
├── managers.py
├── apps.py
├── admin.py
├── __init__.py
├── tests/
    ├── __init__.py
    ├── test_constants.py
    ├── test_factory.py
    └── tests.py
└── migrations/
```

- **views.py**: Contains all the ViewSets from the DRF. If this file is growing too much, it can be splitted in files without alterating the functionality of the views. If the views are going to be divided in files, each file must be grouped by category or topic for this specific app. A singular ViewSet must not be divided, only if there are more than once class in it.
- **urls.py**: Contains all the routers and url patterns from DRF and Django that are imported in `settings.py`
- **serializers.py**: All the serializers from DRF to serialize the data for the http response. If this file is growing too much, it can be splitted in files without alterating the functionality of the serializers. If the serializers are going to be divided in files, each file must be grouped by category or topic for this specific app. A singular serializer must not be divided, only if there are more than once class in it.
- **models**: Contains all the models for the database as Django has.
- **apps.py**: Contains the `AppConfig` from django. Its very important to remark that, because the app is inside `apps/` folder, the name must start with `apps`. Example:

```python
from django.apps import AppConfig


class NotificationsConfig(AppConfig):
    name = 'apps.notifications'
    verbose_name = 'Notifications'
```

- **admin.py**: Contains all the ModelAdmin classes and/or anything about the Django admin page.
- **tests/**: This folder contains all the tests for this app. There are divided in files:
  - **test_constants.py**: All the constant variables to use specific for this app
  - **test_factory**: All the classes or functions to build/create objects for the test
  - **test.py**: Contains all the actual tests for the specific app. If this file is growing too much, it can be splitted in files without alterating the functionality of the tests. If the tests are going to be divided in files, each file will be a group of tests by category or topic for this specific app. 

#### Common app

### Model base
### Configuration

The main folder where the configuraton is named `config/`

## Frontend

### Build

`pnpm`, `Vite`

### Linter

### Technologies

`vuejs` 3 and `vuetify` 4

### Good practices
### Views and components
### Configuration
