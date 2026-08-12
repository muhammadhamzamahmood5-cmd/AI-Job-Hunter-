from flask_login import UserMixin
from app import db
from datetime import datetime, timezone

class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    
    # Profile fields (minimal)
    name = db.Column(db.String(100))
    city = db.Column(db.String(100))
    country = db.Column(db.String(100))
    desired_job_title = db.Column(db.String(100))
    preferred_location = db.Column(db.String(100))
    work_type = db.Column(db.String(50))
    
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    # Relationship to resume
    resume = db.relationship("Resume", back_populates="user", uselist=False, cascade="all, delete-orphan")
