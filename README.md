# agentic

A library of skills, tools and instructions that make everyday software work easier with AI. It's meant to cover many technologies and kinds of work: backend, frontend, design, documentation, testing, security and more. Written by [jasocami](https://github.com/jasocami).

The skills use the open [Agent Skills](https://agentskills.io/specification) format, which several coding agents read. I have tested them with [Claude Code](https://claude.com/claude-code) only. The library grows as I need new things.

## What's here today

| Area | Available now | Planned |
| -- | -- | -- |
| Backend | FastAPI | Django |
| Frontend | Vue and Vuetify | |
| Database | Migrations with Alembic | Django migrations |
| Documentation and writing | Docs checks, natural writing | |
| Git and environments | Commits, pull requests, Docker and uv | |
| Design | | New skills |
| Testing | Tests come with the generated projects | Dedicated skills |
| Security | Login comes with the generated projects | Dedicated skills |

## Example: a new app from one request

```text
You:    I want to build a new app to track invoices. FastAPI and Vue, with login.
Agent:  asks for the name, the folder, your first model and a few choices, shows a plan and waits for your approval.
        Then it creates the project, runs the checks and tells you how to start it.
```

A new project is a repository that runs in Docker, with these parts:

- **Backend:** FastAPI, SQLAlchemy, Alembic and PostgreSQL, with one error format, API examples checked by a test, import rules checked by a test, and pytest, ruff and mypy set up.
- **Frontend:** Vue 3, TypeScript, Vite, Vuetify and Pinia, with a layout, shared components, an API client, Vitest, ESLint and Prettier.
- **Login, if you choose it:** registration, sign in, short-lived access tokens with rotating refresh tokens, password change, profile and a staff page to manage users.
- **Your first app, if you name one:** for example `masterdata` and `Category`, with a table, `/api/masterdata/categories`, a list page to add, edit and delete, and tests.
- **Repository:** Makefile, Docker Compose with Adminer, a `docs/` folder with an index and rules, `AGENTS.md` and `CLAUDE.md`, Git hooks and a pull request template.

A backend or a frontend on its own works too.

## Skills

### Projects and features

| Skill | What it does |
| -- | -- |
| [start-project-scaffold](skills/start-project-scaffold/SKILL.md) | Creates a whole new project and calls the skills it needs |
| [create-fastapi-project](skills/create-fastapi-project/SKILL.md) | Creates a FastAPI backend |
| [create-vuejs-project](skills/create-vuejs-project/SKILL.md) | Creates a Vue and Vuetify frontend |
| [create-fastapi-app](skills/create-fastapi-app/SKILL.md) | Adds one app to the backend, with its endpoints under `/api/<app>/<resources>` |
| [create-vuejs-app](skills/create-vuejs-app/SKILL.md) | Adds one feature to the frontend and asks where it goes in the menu and who can see it |
| [add-project-login](skills/add-project-login/SKILL.md) | Adds users and login to the backend, the frontend or both |
| [change-project-feature](skills/change-project-feature/SKILL.md) | Changes something that exists, through database, API, tests, UI and docs |

### Database

| Skill | What it does |
| -- | -- |
| [db-migration](skills/db-migration/SKILL.md) | Creates, reviews, applies and rolls back database migrations |

### Documentation and writing

| Skill | What it does |
| -- | -- |
| [sync-docs](skills/sync-docs/SKILL.md) | Checks the docs against the code and fixes them after you approve |
| [human-writing](skills/human-writing/SKILL.md) | Writes text in English or Spanish that reads like a person wrote it |

### Git and environments

| Skill | What it does |
| -- | -- |
| [commit](skills/commit/SKILL.md) | Commits with Conventional Commits, branch protection and your approval |
| [pull-request](skills/pull-request/SKILL.md) | Opens and updates pull requests, and never merges them |
| [venv-uv](skills/venv-uv/SKILL.md) | Runs Python in Docker first, and keeps your machine clean when it can't |

## Requirements

- A coding agent that supports Agent Skills
- For the project, feature and database skills: Docker with Compose, Git, Make and Python 3

You don't need Node on your machine. [uv](https://docs.astral.sh/uv/) is only needed to run the backend outside Docker, and `venv-uv` expects the shell helpers from [this gist](https://gist.github.com/jasocami/2939b33dfbcff129692325cb2e292834#file-bashrc_uv) when you do.

## Install

Each agent reads skills from its own folder:

| Agent | Your user folder |
| -- | -- |
| [Claude Code](https://claude.com/claude-code) | `~/.claude/skills/` |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.agents/skills/` or `~/.gemini/skills/` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | `~/.agents/skills/` or `~/.copilot/skills/` |

Clone the repo, then copy the skills for the agents you use. A skill you already have under the same name gets mixed with this one, so check the folder first.

```bash
git clone https://github.com/jasocami/agentic.git

# Claude Code
mkdir -p ~/.claude/skills
cp -r agentic/skills/* ~/.claude/skills/

# Codex, Gemini CLI and GitHub Copilot
mkdir -p ~/.agents/skills
cp -r agentic/skills/* ~/.agents/skills/
```

To use them in a single project, copy them to the same folder inside it, such as `.claude/skills/` or `.agents/skills/`. You can copy only the skills you want, but the project, feature, database and `sync-docs` skills call each other, so install those together.

Then describe what you want, or call a skill by name. In Claude Code that looks like `/start-project-scaffold`.

## Good to know about the project skills

- New projects use the latest stable release of each tool, and the LTS line for Node. TypeScript is held at 6.0 and `sass-embedded` at 1.x until ESLint and Vite support the newer releases.
- A newer release than the ones I tested can break a template. The skills tell the agent to fix the code, or to propose a version limit.
- Generated projects pass their lint, type and test checks. I haven't clicked through the pages in a real browser.
- Read the plan the agent shows before you approve it. The skills download packages and run containers on your machine.

## Also in this repo

- [skill-structure.md](skill-structure.md): how a skill is laid out here, and how templates and placeholders work.
- [instructions/global.md](instructions/global.md): the engineering rules I give my agent in every project.
- [prompt.md](prompt.md): a prompt for writing a documentation guide for AI agents. (in progress)

## License

[MIT](LICENSE). Use it, change it and share it, and keep the copyright notice.
