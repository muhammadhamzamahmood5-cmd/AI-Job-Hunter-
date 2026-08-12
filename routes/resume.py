import os
import uuid
import json
import logging
from werkzeug.utils import secure_filename
from flask import Blueprint, render_template, request, flash, redirect, url_for, current_app
from flask_login import login_required, current_user
from app import db
from models import Resume
from services.resume_service import extract_text_from_pdf, extract_text_from_docx, analyze_resume_text

logger = logging.getLogger(__name__)
resume_bp = Blueprint("resume", __name__)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']

@resume_bp.route("/")
@login_required
def index():
    # If the user has a resume, load it.
    resume = Resume.query.filter_by(user_id=current_user.id).first()
    return render_template("resume.html", resume=resume)

@resume_bp.route("/upload", methods=["POST"])
@login_required
def upload():
    if "resume_file" not in request.files:
        flash("No file part provided", "danger")
        return redirect(url_for("resume.index"))

    file = request.files["resume_file"]
    if file.filename == "":
        flash("No selected file", "danger")
        return redirect(url_for("resume.index"))

    if not allowed_file(file.filename):
        flash("Invalid file type. Please upload a PDF or DOCX file.", "danger")
        return redirect(url_for("resume.index"))

    # Ensure max file size validation here or trust Flask's MAX_CONTENT_LENGTH
    # Secure random filename: user_id + uuid + ext
    ext = file.filename.rsplit('.', 1)[1].lower()
    safe_filename = f"{current_user.id}_{uuid.uuid4().hex}.{ext}"
    uploads_dir = os.path.join(current_app.config['UPLOAD_FOLDER'], 'resumes')
    os.makedirs(uploads_dir, exist_ok=True)
    
    file_path = os.path.join(uploads_dir, safe_filename)
    file.save(file_path)
    file_size = os.path.getsize(file_path)

    # Extract Text
    text = ""
    if ext == 'pdf':
        text = extract_text_from_pdf(file_path)
    elif ext == 'docx':
        text = extract_text_from_docx(file_path)

    if not text:
        # Don't crash, but warn user
        flash("Could not read text from this file. Please ensure it is a text-based document.", "warning")

    # If the user already has a resume, we replace it securely
    old_resume = Resume.query.filter_by(user_id=current_user.id).first()
    if old_resume:
        old_path = os.path.join(uploads_dir, old_resume.stored_filename)
        if os.path.exists(old_path):
            os.remove(old_path)
        db.session.delete(old_resume)
        db.session.commit()

    # Create new Resume record
    resume = Resume(
        user_id=current_user.id,
        original_filename=secure_filename(file.filename),
        stored_filename=safe_filename,
        file_type=ext.upper(),
        file_size=file_size,
        extracted_text=text
    )
    
    # Process AI if we have text
    if text:
        analysis = analyze_resume_text(text)
        if "error" in analysis:
            flash(analysis["error"], "warning")
        else:
            resume.summary = analysis.get("summary", "")
            resume.skills = json.dumps(analysis.get("skills", []))
            resume.education = json.dumps(analysis.get("education", []))
            resume.experience = json.dumps(analysis.get("experience", []))
            resume.projects = json.dumps(analysis.get("projects", []))
            resume.certifications = json.dumps(analysis.get("certifications", []))
            flash("Resume successfully uploaded and analyzed!", "success")
    else:
        flash("Resume uploaded, but no text could be extracted for analysis.", "success")
        
    db.session.add(resume)
    db.session.commit()

    return redirect(url_for("resume.index"))

@resume_bp.route("/reanalyze", methods=["POST"])
@login_required
def reanalyze():
    resume = Resume.query.filter_by(user_id=current_user.id).first()
    if not resume:
        flash("No active resume to analyze.", "warning")
        return redirect(url_for("resume.index"))
        
    if not resume.extracted_text:
        flash("No text to analyze in the current resume.", "warning")
        return redirect(url_for("resume.index"))

    analysis = analyze_resume_text(resume.extracted_text)
    if "error" in analysis:
        flash(analysis["error"], "warning")
    else:
        resume.summary = analysis.get("summary", "")
        resume.skills = json.dumps(analysis.get("skills", []))
        resume.education = json.dumps(analysis.get("education", []))
        resume.experience = json.dumps(analysis.get("experience", []))
        resume.projects = json.dumps(analysis.get("projects", []))
        resume.certifications = json.dumps(analysis.get("certifications", []))
        db.session.commit()
        flash("Resume re-analyzed successfully!", "success")

    return redirect(url_for("resume.index"))

@resume_bp.route("/delete", methods=["POST"])
@login_required
def delete():
    resume = Resume.query.filter_by(user_id=current_user.id).first()
    if resume:
        uploads_dir = os.path.join(current_app.config['UPLOAD_FOLDER'], 'resumes')
        file_path = os.path.join(uploads_dir, resume.stored_filename)
        
        # Securely delete file
        if os.path.exists(file_path):
            os.remove(file_path)
            
        db.session.delete(resume)
        db.session.commit()
        flash("Resume successfully deleted.", "success")
        
    return redirect(url_for("resume.index"))
