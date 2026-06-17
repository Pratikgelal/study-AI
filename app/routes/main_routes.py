from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from app.controllers.main_controller import (
    register_user, login_user_ctrl, logout_user_ctrl,
    upload_note, get_user_notes, get_note, delete_note, get_dashboard_stats
)

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return render_template('index.html')


@main_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm = request.form.get('confirm_password', '')
        if not all([name, email, password]):
            flash('All fields are required.', 'danger')
        elif password != confirm:
            flash('Passwords do not match.', 'danger')
        elif len(password) < 8:
            flash('Password must be at least 8 characters.', 'danger')
        else:
            if register_user(name, email, password):
                return redirect(url_for('main.login'))
    return render_template('register.html')


@main_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        remember = bool(request.form.get('remember'))
        if login_user_ctrl(email, password, remember):
            next_page = request.args.get('next')
            return redirect(next_page or url_for('main.dashboard'))
    return render_template('login.html')


@main_bp.route('/logout')
@login_required
def logout():
    logout_user_ctrl()
    flash('You have been logged out.', 'info')
    return redirect(url_for('main.index'))


@main_bp.route('/dashboard')
@login_required
def dashboard():
    stats = get_dashboard_stats(current_user.id)
    return render_template('dashboard.html', **stats)


@main_bp.route('/upload', methods=['GET', 'POST'])
@login_required
def upload():
    if request.method == 'POST':
        file = request.files.get('file')
        title = request.form.get('title', '').strip()
        note = upload_note(file, title, current_user.id)
        if note:
            return redirect(url_for('main.notes'))
    return render_template('upload.html')


@main_bp.route('/notes')
@login_required
def notes():
    user_notes = get_user_notes(current_user.id)
    return render_template('notes.html', notes=user_notes)


@main_bp.route('/notes/<int:note_id>')
@login_required
def note_detail(note_id):
    note = get_note(note_id, current_user.id)
    return render_template('note_detail.html', note=note)


@main_bp.route('/notes/<int:note_id>/delete', methods=['POST'])
@login_required
def delete_note_route(note_id):
    delete_note(note_id, current_user.id)
    return redirect(url_for('main.notes'))
