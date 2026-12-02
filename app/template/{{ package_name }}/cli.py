"""Command-line commands, registered on the ``flask`` CLI by ``create_app``."""

from __future__ import annotations

import click
from flask import Flask
from sqlalchemy import select

from .extensions import db
from .models import MIN_PASSWORD_LENGTH, User


def register_cli(app: Flask) -> None:
    """Add the ``create-user`` command to the app's ``flask`` CLI."""

    @app.cli.command("create-user")
    @click.argument("username")
    @click.argument("email")
    @click.option("--password", prompt=True, hide_input=True, confirmation_prompt=True)
    def create_user(username: str, email: str, password: str) -> None:
        """Create an account; the password is prompted for, not taken as an argument."""
        if len(password) < MIN_PASSWORD_LENGTH:
            raise click.ClickException(
                f"Password must be at least {MIN_PASSWORD_LENGTH} characters."
            )
        taken = db.session.scalar(
            select(User).where((User.username == username) | (User.email == email))
        )
        if taken is not None:
            raise click.ClickException("That username or email is already registered.")
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        click.echo(f"Created user {username}.")
