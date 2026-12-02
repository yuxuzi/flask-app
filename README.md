# Flask web app

A reference pack provided by the pytemplate-hub maintainer. Adapted from
[cookiecutter-flask/cookiecutter-flask](https://github.com/cookiecutter-flask/cookiecutter-flask)
(MIT); not affiliated with or endorsed by its authors.

A Flask 3 starting point: an app factory, two blueprints, accounts with registration and login,
CSRF-protected forms, SQLAlchemy 2 models with migrations, and offline pytest tests. An optional
component adds a small JSON API. Copy it, change it, and grow it.

## Differences from the original

- Flask 3 and SQLAlchemy 2 only: `Mapped` typed models, `select()` queries, and Flask-SQLAlchemy 3.1.
- Settings come from the environment through one `Settings` class; the app refuses to start without
  `SECRET_KEY`. The original used `environs` and shipped defaults for several values.
- No webpack, npm, Node, or asset bundling. The CSS is one plain file served as is.
- No pipenv, Heroku, Docker, supervisord, or Procfile files. The project is a uv project.
- No bcrypt, Flask-Caching, Flask-DebugToolbar, or flask-static-digest. Passwords use Werkzeug's
  password hashing, which Flask already depends on.
- No account activation step: accounts are active when created. Add one before public sign-up.
- Tests use the Flask test client on in-memory SQLite, with no database server.
- The original's `test` and `lint` wrapper commands are not carried over; use `uv run pytest` and the
  ruff and mypy commands. The `create-user` CLI command is new.
- The optional `api` component is new; the original has no JSON API.

## What you get

Generated project (`my-app/my_app/` is the package):

```text
my_app/
  pyproject.toml          # uv_build, ruff, mypy strict, pytest
  README.md  AGENTS.md  CLAUDE.md  .env.example  .gitignore
  migrations/             # Alembic scripts from Flask-Migrate (initial users table)
  my_app/
    app.py                # create_app(): extensions, blueprints, CLI
    settings.py           # Settings.from_env(), SECRET_KEY required
    extensions.py         # db, migrate, login_manager, csrf
    models.py             # User, with password hashing and the login loader
    cli.py                # flask create-user
    public/               # home, register, login, logout; forms.py with CSRF forms
    user/                 # members list and profile pages, login required
    api/                  # only with the api component: /api/v1/users
    templates/            # Jinja pages and a macro for form fields
    static/css/style.css  # plain CSS
  tests/                  # settings, models, pages, CSRF, CLI, user pages, migrations
```

## Profiles and components

| Kind | Id | Status | What it adds |
| --- | --- | --- | --- |
| Profile | `app` | stable | The web app above, with accounts, forms, migrations, and offline tests |
| Component | `api` | stable | `/api/v1/users`: a JSON list of usernames for logged-in callers only, with tests |

The `api` component is optional; select it with `-c api`.

## Create a project

```bash
uvx pytemplate-uv@latest create my-app -p app --template gh:yuxuzi/flask-app --template-ref v1.0.0 -y
```

Add `-c api` for the JSON API component.

## What the generated checks run

Lifecycle, in order: `uv sync`, `uv run ruff check .`, `uv run ruff format --check .`,
`uv run mypy <package> tests`, and `uv run pytest`. The tests are offline and use in-memory or
temporary SQLite files only. They do not start the server, test HTTPS or cookie flags, test deployment,
or check a PostgreSQL database. Ruff does not check the generated `migrations/` folder.

## Customizing

Fork the repository or copy the files you need, edit the files under `app/template/`, and tag your
own version. Keep `pytemplate-pack.toml`, `copier.yml`, `questions.yml`, and `app/profile.toml`
consistent with the template files, and keep `components/api.toml`'s `paths` matching the files.

## License

The pack and its generated projects: see [LICENSE](LICENSE). The pack's LICENSE keeps the original
MIT copyright line. The generated project's own license is the `license` answer you give.
