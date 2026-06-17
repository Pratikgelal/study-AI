from flask import flash
from flask_login import login_user, logout_user
from app import db
from app.models.user_model import User
from app.models.notes_model import Note
from app.models.quiz_model import Quiz, ChatHistory
from app.helpers import save_uploaded_file, allowed_file, delete_file
from app.services.file_processor import extract_text
import os


# ── Auth ──────────────────────────────────────────────────────────────────────

def register_user(name, email, password):
    if User.query.filter_by(email=email).first():
        flash('An account with that email already exists.', 'danger')
        return False
    user = User(name=name, email=email)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    flash('Account created! You can now log in.', 'success')
    return True


def login_user_ctrl(email, password, remember=False):
    user = User.query.filter_by(email=email).first()
    if user and user.check_password(password):
        login_user(user, remember=remember)
        return True
    flash('Invalid email or password.', 'danger')
    return False


def logout_user_ctrl():
    logout_user()


# ── Notes ─────────────────────────────────────────────────────────────────────

def upload_note(file, title, user_id):
    if not file or file.filename == '':
        flash('No file selected.', 'danger')
        return None
    if not allowed_file(file.filename):
        flash('Only PDF and TXT files are allowed.', 'danger')
        return None

    filename, filepath = save_uploaded_file(file)
    try:
        text = extract_text(filepath)
    except Exception as e:
        delete_file(filepath)
        flash(f'Could not extract text: {str(e)}', 'danger')
        return None

    note = Note(
        user_id=user_id,
        title=title or filename,
        file_path=filepath,
        extracted_text=text
    )
    db.session.add(note)
    db.session.commit()
    flash('Notes uploaded and processed successfully!', 'success')
    return note


def get_user_notes(user_id):
    return Note.query.filter_by(user_id=user_id).order_by(Note.uploaded_at.desc()).all()


def get_note(note_id, user_id):
    return Note.query.filter_by(id=note_id, user_id=user_id).first_or_404()


def delete_note(note_id, user_id):
    note = Note.query.filter_by(id=note_id, user_id=user_id).first_or_404()
    if note.file_path:
        delete_file(note.file_path)
    db.session.delete(note)
    db.session.commit()
    flash('Note deleted.', 'success')


# ── Dashboard stats ───────────────────────────────────────────────────────────

def get_dashboard_stats(user_id):
    notes_count = Note.query.filter_by(user_id=user_id).count()
    quizzes_count = Quiz.query.filter_by(user_id=user_id).count()
    chats_count = ChatHistory.query.filter_by(user_id=user_id).count()
    recent_notes = Note.query.filter_by(user_id=user_id).order_by(Note.uploaded_at.desc()).limit(5).all()
    recent_chats = ChatHistory.query.filter_by(user_id=user_id).order_by(ChatHistory.created_at.desc()).limit(5).all()
    return {
        'notes_count': notes_count,
        'quizzes_count': quizzes_count,
        'chats_count': chats_count,
        'recent_notes': recent_notes,
        'recent_chats': recent_chats,
    }
