"""
routes/main.py – Main / public blueprint.
Handles the dashboard and root redirect.
"""
import logging
from flask import Blueprint, render_template

logger = logging.getLogger(__name__)

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    """Root – render dashboard (Phase 1: mock data only)."""
    # Phase 1: placeholder stats; real data injected from Phase 2 onwards
    stats = {
        "jobs_found": 0,
        "excellent_matches": 0,
        "saved_jobs": 0,
        "applied_jobs": 0,
    }
    recent_jobs: list = []
    return render_template("dashboard.html", stats=stats, recent_jobs=recent_jobs)


@main_bp.route("/dashboard")
def dashboard():
    """Explicit dashboard URL – same as index."""
    return index()
