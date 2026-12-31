# Where documentation goes

Keep the project's own structure if it has one, and do not move a page only to match this table. Otherwise:

| Place | Holds |
| -- | -- |
| `README.md` | What the project is, first run, URLs. Links into `docs/`. |
| `docs/README.md` | The index: every page with one line, and what to read before a change. |
| `docs/rules.md` | Rules that must not be broken, each stated once. |
| `docs/product.md`, `docs/planned.md` | What the product does, and agreed future work. |
| `docs/architecture/` | Structure, decisions, Docker, environment, commands, git and releases. |
| `docs/backend/`, `docs/frontend/` | How each side works. |
| `docs/database/` | Data model and migrations. |
| `docs/security/` | Login, permissions, data access. |

The list is a starting point. Create a folder when a topic fits none of these, such as `docs/integrations/` for external services or `docs/operations/` for deploys and backups, and a page when a topic has outgrown a section. One page covers one topic. Do not create empty pages or folders.

Every fact has one home. Other pages link to it. A new, moved or removed page changes the index and every link to it in the same edit.
