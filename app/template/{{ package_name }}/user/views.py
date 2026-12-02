"""Routes that need a login."""

from __future__ import annotations

from flask import Blueprint, abort, render_template
from flask_login import login_required
from sqlalchemy import select

from ..extensions import db
from ..models import User

bp = Blueprint("user", __name__, url_prefix="/user")


@bp.get("/")
@login_required  # type: ignore[untyped-decorator]  # Flask-Login is untyped
def members() -> str:
    """List every account, by username."""
    users = db.session.scalars(select(User).order_by(User.username)).all()
    return render_template("user/members.html", users=users)


@bp.get("/<username>")
@login_required  # type: ignore[untyped-decorator]  # Flask-Login is untyped
def profile(username: str) -> str:
    """Show one account; an unknown username is a 404."""
    user = db.session.scalar(select(User).where(User.username == username))
    if user is None:
        abort(404)
    return render_template("user/profile.html", user=user)
