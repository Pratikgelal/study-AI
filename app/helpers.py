import os
import uuid
from werkzeug.utils import secure_filename
from flask import current_app
from app.constants import ALLOWED_EXTENSIONS


def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def save_uploaded_file(file):
    """Save uploaded file with a unique name. Returns (filename, filepath)."""
    original = secure_filename(file.filename)
    ext = original.rsplit('.', 1)[1].lower()
    unique_name = f"{uuid.uuid4().hex}.{ext}"
    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], unique_name)
    file.save(filepath)
    return unique_name, filepath


def delete_file(file_path):
    """Safely delete a file from disk."""
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            return True
    except Exception:
        pass
    return False


def truncate_text(text, max_chars=300):
    """Truncate text with ellipsis."""
    if len(text) <= max_chars:
        return text
    return text[:max_chars].rsplit(' ', 1)[0] + '...'


def format_datetime(dt):
    """Format datetime for display."""
    if dt is None:
        return ''
    return dt.strftime('%b %d, %Y at %I:%M %p')
