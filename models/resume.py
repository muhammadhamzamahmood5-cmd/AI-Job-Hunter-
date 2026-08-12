import json
from app import db
from datetime import datetime, timezone

class Resume(db.Model):
    __tablename__ = "resumes"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    
    original_filename = db.Column(db.String(255), nullable=False)
    stored_filename = db.Column(db.String(255), nullable=False, unique=True)
    file_type = db.Column(db.String(10), nullable=False)
    file_size = db.Column(db.Integer, nullable=False) # in bytes
    
    # Raw extracted text
    extracted_text = db.Column(db.Text)
    
    # AI Extracted Data (JSON strings for sqlite compat)
    skills = db.Column(db.Text)
    education = db.Column(db.Text)
    experience = db.Column(db.Text)
    projects = db.Column(db.Text)
    certifications = db.Column(db.Text)
    summary = db.Column(db.Text)
    
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    user = db.relationship("User", back_populates="resume")

    # Helper properties for JSON decoding
    @property
    def skills_list(self):
        try: return json.loads(self.skills) if self.skills else []
        except: return []
        
    @property
    def education_list(self):
        try: return json.loads(self.education) if self.education else []
        except: return []
        
    @property
    def experience_list(self):
        try: return json.loads(self.experience) if self.experience else []
        except: return []
        
    @property
    def projects_list(self):
        try: return json.loads(self.projects) if self.projects else []
        except: return []
        
    @property
    def certifications_list(self):
        try: return json.loads(self.certifications) if self.certifications else []
        except: return []
