# How a skill is structured

Each skill has its own folder in `skills/`, and the folder name matches the `name` in its `SKILL.md`. Only `SKILL.md` is required. Add the other folders when the skill needs them.

```
skills/<skill-name>/
├── SKILL.md
├── references/
├── scripts/
└── assets/
```

| Path | What goes in it |
| -- | -- |
| `SKILL.md` | `name` and `description` at the top, then the steps the agent follows. The agent reads the description to decide when to use the skill, so say what it does, when to use it and when not to. |
| `references/` | Detail the agent reads only when a step asks for it, such as one file per stack (`fastapi.md`, `vuejs.md`). |
| `scripts/` | Code the agent runs instead of doing the work by hand, such as `kit.py`, which fills in templates. |
| `assets/` | Templates and other files that end up in the user's project. |

In commands inside a skill, `<skill-dir>` means the folder that holds its `SKILL.md`.

## Templates

A template folder that `kit.py` reads has up to two subfolders. Paths inside them mirror the user's project.

| Folder | What goes in it | What `kit.py` does |
| -- | -- | -- |
| `files/` | Whole files | Copies them. An existing file is kept, unless it contains `<!-- starter -->`. |
| `blocks/` | Pieces to add to a shared file, named `<file>@<marker>` | Inserts the piece above the line that holds `[marker]`. |

For example, `blocks/__BACKEND_DIR__/config/main.py@routers` goes into `config/main.py`, above the `# [routers]` line. The marker stays, so later skills can use it too. Running `kit.py` twice doesn't add the piece again. If a marker is missing, the script lists the blocks you have to add by hand.

## Placeholders such as `__APP__`

A name in capitals between double underscores is a placeholder. It works in folder names, file names and file contents.

```bash
python3 <skill-dir>/scripts/kit.py <assets> <project> --set BACKEND_DIR=backend
```

`kit.py` replaces `__BACKEND_DIR__` with `backend`. If any placeholder has no value, it stops before writing anything. Lowercase names such as `__init__.py` and `__tests__/` are left alone.

### App and model names

`create-fastapi-app` and `create-vuejs-app` use `crud.py`. You give it an app name and a model name, and it works out the other spellings before calling `kit.py`.

```bash
python3 <skill-dir>/scripts/crud.py <assets> <project> masterdata Category --set BACKEND_DIR=backend
```

| Placeholder | Result |
| -- | -- |
| `__APP__`, `__APP_SLUG__` | `masterdata` (underscores become hyphens in the slug) |
| `__MODEL__` | `Category` |
| `__ONE__`, `__ONE_CONST__` | `category`, `CATEGORY` |
| `__ONE_LABEL__`, `__ONE_TITLE__` | `category`, `Category` |
| `__MANY__`, `__MANY_SLUG__`, `__MANY_LABEL__` | `categories` (a two-word name would use `_`, `-` or a space) |
| `__MANY_TITLE__`, `__MANY_PASCAL__`, `__MANY_CAMEL__` | `Categories`, `Categories`, `categories` |

So `apps/__APP__/models.py` becomes `apps/masterdata/models.py`, and `test___APP_____MANY__.py` becomes `test_masterdata_categories.py`. For an irregular plural, add `--plural People`.

## When you change a skill

- To add a placeholder, write it in the template and pass it with `--set`. A new spelling of the app or model name goes in `names()` in `crud.py`.
- Each skill carries its own copy of `kit.py`, and both app skills carry `crud.py`. If you change one, copy it to the others.
- To rename a skill, change the folder and the `name`, then search the repo for the old name.
- Add new skills to the table in [README.md](README.md).
