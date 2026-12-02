"""Public routes: home, registration, login, and logout."""

from __future__ import annotations

from urllib.parse import urlsplit

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask.typing import ResponseReturnValue
from flask_login import current_user, login_required, login_user, logout_user
from sqlalchemy import select

from ..extensions import db
from ..models import User
from .forms import LoginForm, RegisterForm

bp = Blueprint("public", __name__)


@bp.get("/")
def home() -> str:
    """Show the landing page."""
    return render_template("public/home.html")


@bp.route("/register", methods=["GET", "POST"])
def register() -> ResponseReturnValue:
    """Create an account, then send the visitor to the login page."""
    if current_user.is_authenticated:
        return redirect(url_for("user.members"))
    form = RegisterForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash("Account created. Log in to continue.", "success")
        return redirect(url_for("public.login"))
    return render_template("public/register.html", form=form)


@bp.route("/login", methods=["GET", "POST"])
def login() -> ResponseReturnValue:
    """Log a user in. Failures give one generic message so usernames are not revealed."""
    if current_user.is_authenticated:
        return redirect(url_for("user.members"))
    form = LoginForm()
    if form.validate_on_submit():
        user = db.session.scalar(select(User).where(User.username == form.username.data))
        if user is not None and user.check_password(form.password.data):
            login_user(user)
            return redirect(_safe_next(request.args.get("next")) or url_for("user.members"))
        flash("Invalid username or password.", "danger")
    return render_template("public/login.html", form=form)


@bp.post("/logout")
@login_required  # type: ignore[untyped-decorator]  # Flask-Login is untyped
def logout() -> ResponseReturnValue:
    """Log the current user out. POST only, so a link elsewhere cannot log people out."""
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("public.home"))


def _safe_next(target: str | None) -> str | None:
    """Return ``target`` only if it is a path on this site; otherwise ``None``."""
    if not target:
        return None
    parts = urlsplit(target)
    if parts.scheme or parts.netloc or not target.startswith("/") or target.startswith("//"):
        return None
    return target
