"""Settings read from the environment, validated once at start-up."""

from __future__ import annotations

import os
from collections.abc import Mapping
from dataclasses import dataclass, field

DEFAULT_DATABASE_URL = "sqlite:///app.db"


class ConfigurationError(RuntimeError):
    """Raised when required configuration is missing or unusable."""


@dataclass(frozen=True)
class Settings:
    """Runtime configuration. ``secret_key`` is hidden from ``repr``."""

    secret_key: str = field(repr=False)
    database_url: str = DEFAULT_DATABASE_URL
    testing: bool = False
    csrf_enabled: bool = True

    @classmethod
    def from_env(cls, environ: Mapping[str, str] | None = None) -> Settings:
        """Read ``SECRET_KEY`` and ``DATABASE_URL`` from the environment.

        ``SECRET_KEY`` is required: the app refuses to start without it, so no
        session is ever signed with a default value.
        """
        env = os.environ if environ is None else environ
        secret_key = env.get("SECRET_KEY", "").strip()
        if not secret_key:
            raise ConfigurationError(
                "SECRET_KEY is not set. Export a long random value, for example: "
                "export SECRET_KEY=$(python -c 'import secrets; print(secrets.token_urlsafe(32))')"
            )
        database_url = env.get("DATABASE_URL", "").strip() or DEFAULT_DATABASE_URL
        return cls(secret_key=secret_key, database_url=database_url)
