"""Primary routes for the Flask application."""

from __future__ import annotations

from flask import Blueprint, jsonify, render_template, request
from flask.wrappers import Response

main_bp = Blueprint("main", __name__)


@main_bp.get("/")
def index() -> str:
    """Render the home page."""
    return render_template("index.html", title="Flask Application")


@main_bp.get("/health")
def health() -> tuple[Response, int]:
    """Return service health status."""
    return jsonify({"status": "ok"}), 200


@main_bp.get("/api/hello")
def api_hello() -> tuple[Response, int]:
    """Return a JSON greeting, optionally customized via the `name` query param."""
    name = request.args.get("name", "World").strip() or "World"
    return jsonify({"message": f"Hello, {name}!"}), 200
