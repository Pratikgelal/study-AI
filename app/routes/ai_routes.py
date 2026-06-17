from flask import Blueprint, render_template, request, redirect, url_for, jsonify
from flask_login import login_required, current_user
from app.controllers.ai_controller import (
    summarize_note, generate_note_quiz, get_quiz,
    get_user_quizzes, chat_with_notes, get_chat_history
)
from app.controllers.main_controller import get_user_notes

ai_bp = Blueprint('ai', __name__)


@ai_bp.route('/summarize/<int:note_id>', methods=['GET', 'POST'])
@login_required
def summarize(note_id):
    summary = None
    style = 'short'
    error = None
    if request.method == 'POST':
        style = request.form.get('style', 'short')
        summary, error = summarize_note(note_id, current_user.id, style)
    from app.controllers.main_controller import get_note
    note = get_note(note_id, current_user.id)
    return render_template('summarize.html', note=note, summary=summary, style=style, error=error)


@ai_bp.route('/quiz/generate/<int:note_id>', methods=['GET', 'POST'])
@login_required
def quiz_generate(note_id):
    error = None
    if request.method == 'POST':
        count = int(request.form.get('count', 5))
        quiz_type = request.form.get('quiz_type', 'mcq')
        quiz, error = generate_note_quiz(note_id, current_user.id, count, quiz_type)
        if quiz:
            return redirect(url_for('ai.quiz_view', quiz_id=quiz.id))
    from app.controllers.main_controller import get_note
    note = get_note(note_id, current_user.id)
    return render_template('quiz_generate.html', note=note, error=error)


@ai_bp.route('/quiz/<int:quiz_id>')
@login_required
def quiz_view(quiz_id):
    quiz, questions = get_quiz(quiz_id, current_user.id)
    return render_template('quiz.html', quiz=quiz, questions=questions)


@ai_bp.route('/quizzes')
@login_required
def quizzes():
    all_quizzes = get_user_quizzes(current_user.id)
    return render_template('quizzes.html', quizzes=all_quizzes)


@ai_bp.route('/chat', methods=['GET', 'POST'])
@login_required
def chat():
    notes = get_user_notes(current_user.id)
    history = get_chat_history(current_user.id)
    return render_template('chat.html', notes=notes, history=history)


@ai_bp.route('/chat/ask', methods=['POST'])
@login_required
def chat_ask():
    data = request.get_json()
    question = data.get('question', '').strip()
    note_id = data.get('note_id')
    if not question or not note_id:
        return jsonify({'error': 'Question and note are required.'}), 400
    answer, error = chat_with_notes(question, int(note_id), current_user.id)
    if error:
        return jsonify({'error': error}), 500
    return jsonify({'answer': answer})
