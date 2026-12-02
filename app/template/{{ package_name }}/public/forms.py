"""Forms for the public blueprint. Flask-WTF adds the CSRF token to each."""

from __future__ import annotations

from flask_wtf import FlaskForm
from sqlalchemy import select
from wtforms import EmailField, PasswordField, StringField
from wtforms.validators import DataRequired, EqualTo, Length, Regexp, ValidationError

from ..extensions import db
from ..models import MIN_PASSWORD_LENGTH, User

USERNAME_PATTERN = r"^[A-Za-z0-9_.-]+$"
EMAIL_PATTERN = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"


class RegisterForm(FlaskForm):  # type: ignore[misc]  # Flask-WTF is untyped
    """Account registration."""

    username = StringField(
        "Username",
        validators=[
            DataRequired(),
            Length(min=3, max=80),
            Regexp(USERNAME_PATTERN, message="Use letters, digits, and . _ - only."),
        ],
    )
    email = EmailField(
        "Email",
        validators=[
            DataRequired(),
            Length(max=254),
            Regexp(EMAIL_PATTERN, message="Enter a valid email address."),
        ],
    )
    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(min=MIN_PASSWORD_LENGTH, max=128)],
    )
    confirm = PasswordField(
        "Confirm password",
        validators=[DataRequired(), EqualTo("password", message="Passwords must match.")],
    )

    def validate_username(self, field: StringField) -> None:
        """Reject a username that is already taken."""
        if db.session.scalar(select(User.id).where(User.username == field.data)) is not None:
            raise ValidationError("That username is taken.")

    def validate_email(self, field: EmailField) -> None:
        """Reject an email address that is already registered."""
        if db.session.scalar(select(User.id).where(User.email == field.data)) is not None:
            raise ValidationError("That email is already registered.")


class LoginForm(FlaskForm):  # type: ignore[misc]  # Flask-WTF is untyped
    """Username and password login."""

    username = StringField("Username", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
