"""
app.py – Flask application factory.
Creates and configures the Flask app instance.
"""
import os
import logging
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect
from flask_mail import Mail

from config import get_config

# ── Extension instances (initialised in create_app) ──────────────────────────
db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()
mail = Mail()


def create_app() -> Flask:
    """Application factory pattern."""
    app = Flask(__name__)

    # ── Load configuration ────────────────────────────────────────────────────
    app.config.from_object(get_config())

    # ── Ensure the uploads directory exists ───────────────────────────────────
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(os.path.join(os.path.dirname(__file__), "database"), exist_ok=True)

    # ── Initialise extensions ─────────────────────────────────────────────────
    db.init_app(app)
    csrf.init_app(app)
    mail.init_app(app)

    login_manager.init_app(app)
    login_manager.login_view = "auth.login"  # type: ignore[assignment]
    login_manager.login_message_category = "info"

    # ── Real user_loader (Phase 2 minimal setup) ──────────────────────────────
    from models import User
    
    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # ── Logging ───────────────────────────────────────────────────────────────
    logging.basicConfig(
        level=logging.DEBUG if app.config.get("DEBUG") else logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )

    # ── Register blueprints ───────────────────────────────────────────────────
    from routes.main import main_bp
    from routes.auth import auth_bp
    from routes.resume import resume_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(resume_bp, url_prefix='/resume')

    # ── Error handlers ────────────────────────────────────────────────────────
    from flask import render_template  # noqa: E402

    @app.errorhandler(404)
    def not_found(e):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(e):
        return render_template("errors/500.html"), 500

    # ── Create DB tables on first run ─────────────────────────────────────────
    with app.app_context():
        import models  # strictly register models before table creation # noqa: F401
        db.create_all()

    return app



# ── Dev entry-point ───────────────────────────────────────────────────────────
if __name__ == "__main__":
    application = create_app()
    application.run(host="0.0.0.0", port=5000, debug=True)
