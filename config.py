"""
config.py – Application configuration classes.
Loads all sensitive values from environment variables via python-dotenv.
"""
import os
from dotenv import load_dotenv

# Load .env if present (development)
load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class BaseConfig:
    """Shared configuration for all environments."""

    # ── Security ──────────────────────────────────────────────────────────────
    SECRET_KEY: str = os.environ.get("SECRET_KEY", "dev-secret-change-me")
    WTF_CSRF_ENABLED: bool = True

    # ── Database ──────────────────────────────────────────────────────────────
    SQLALCHEMY_DATABASE_URI: str = os.environ.get(
        "DATABASE_URL",
        f"sqlite:///{os.path.join(BASE_DIR, 'database', 'ai_job_hunter.db')}",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS: bool = False

    # ── Uploads ───────────────────────────────────────────────────────────────
    UPLOAD_FOLDER: str = os.path.join(BASE_DIR, "uploads")
    MAX_CONTENT_LENGTH: int = 5 * 1024 * 1024  # 5 MB
    ALLOWED_EXTENSIONS: set = {"pdf", "docx"}

    # ── Mail ──────────────────────────────────────────────────────────────────
    MAIL_SERVER: str = os.environ.get("MAIL_SERVER", "smtp.gmail.com")
    MAIL_PORT: int = int(os.environ.get("MAIL_PORT", 587))
    MAIL_USE_TLS: bool = os.environ.get("MAIL_USE_TLS", "true").lower() == "true"
    MAIL_USERNAME: str = os.environ.get("MAIL_USERNAME", "")
    MAIL_PASSWORD: str = os.environ.get("MAIL_PASSWORD", "")
    MAIL_DEFAULT_SENDER: str = os.environ.get("MAIL_DEFAULT_SENDER", "")

    # ── LLM ───────────────────────────────────────────────────────────────────
    LLM_PROVIDER: str = os.environ.get("LLM_PROVIDER", "openai")
    OPENAI_API_KEY: str = os.environ.get("OPENAI_API_KEY", "")
    GEMINI_API_KEY: str = os.environ.get("GEMINI_API_KEY", "")

    # ── Job Sources ───────────────────────────────────────────────────────────
    ADZUNA_APP_ID: str = os.environ.get("ADZUNA_APP_ID", "")
    ADZUNA_APP_KEY: str = os.environ.get("ADZUNA_APP_KEY", "")
    REMOTIVE_ENABLED: bool = os.environ.get("REMOTIVE_ENABLED", "true").lower() == "true"

    # ── Scheduler ─────────────────────────────────────────────────────────────
    SCHEDULER_INTERVAL: str = os.environ.get("SCHEDULER_INTERVAL", "daily")

    # ── AI Match Threshold ────────────────────────────────────────────────────
    DEFAULT_MIN_MATCH_SCORE: int = 75  # Minimum score (%) to surface a job


class DevelopmentConfig(BaseConfig):
    DEBUG: bool = True
    TESTING: bool = False


class ProductionConfig(BaseConfig):
    DEBUG: bool = False
    TESTING: bool = False
    # In production always set SECRET_KEY from environment
    WTF_CSRF_ENABLED: bool = True


class TestingConfig(BaseConfig):
    TESTING: bool = True
    WTF_CSRF_ENABLED: bool = False
    SQLALCHEMY_DATABASE_URI: str = "sqlite:///:memory:"


# Map FLASK_ENV → config class
config_map = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
}


def get_config() -> type:
    """Return the appropriate config class based on FLASK_ENV."""
    env = os.environ.get("FLASK_ENV", "development")
    return config_map.get(env, DevelopmentConfig)
