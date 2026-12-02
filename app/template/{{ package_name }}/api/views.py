"""JSON API routes. The API answers to the web login's session cookie only."""

from __future__ import annotations

from flask import Blueprint, jsonify
from flask.typing import ResponseReturnValue
from flask_login import current_user
from sqlalchemy import select

from ..extensions import db
from ..models import User

bp = Blueprint("api", __name__, url_prefix="/api/v1")


@bp.get("/users")
def list_users() -> ResponseReturnValue:
    """Return id and username for every account; 401 JSON unless logged in."""
    if not current_user.is_authenticated:
        return jsonify(error="login required"), 401
    rows = db.session.execute(select(User.id, User.username).order_by(User.username)).all()
    return jsonify(users=[{"id": row.id, "username": row.username} for row in rows])
