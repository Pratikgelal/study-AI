import json
from flask import flash
from app import db
from app.models.notes_model import Note
from app.models.quiz_model import Quiz, ChatHistory
from app.services.summarizer import get_summary
from app.services.quiz_generator import create_quiz
from app.ai_service import answer_question


def summarize_note(note_id, user_id, style='short'):
    note = Note.query.filter_by(id=note_id, user_id=user_id).first_or_404()
    if not note.extracted_text:
        return None, 'No text found in this note.'
    try:
        summary = get_summary(note.extracted_text, style=style)
        return summary, None
    except Exception as e:
        return None, str(e)


def generate_note_quiz(note_id, user_id, count=5, quiz_type='mcq'):
    note = Note.query.filter_by(id=note_id, user_id=user_id).first_or_404()
    if not note.extracted_text:
        return None, 'No text found in this note.'
    try:
        questions = create_quiz(note.extracted_text, count=count, quiz_type=quiz_type)
        quiz = Quiz(
            user_id=user_id,
            note_id=note_id,
            quiz_json=json.dumps(questions)
        )
        db.session.add(quiz)
        db.session.commit()
        return quiz, None
    except Exception as e:
        return None, str(e)


def get_quiz(quiz_id, user_id):
    quiz = Quiz.query.filter_by(id=quiz_id, user_id=user_id).first_or_404()
    questions = json.loads(quiz.quiz_json)
    return quiz, questions


def get_user_quizzes(user_id):
    return Quiz.query.filter_by(user_id=user_id).order_by(Quiz.created_at.desc()).all()


def chat_with_notes(question, note_id, user_id):
    note = Note.query.filter_by(id=note_id, user_id=user_id).first_or_404()
    if not note.extracted_text:
        return None, 'This note has no extracted text to query.'
    try:
        answer = answer_question(question, note.extracted_text)
        history = ChatHistory(user_id=user_id, question=question, answer=answer)
        db.session.add(history)
        db.session.commit()
        return answer, None
    except Exception as e:
        return None, str(e)


def get_chat_history(user_id, limit=50):
    return ChatHistory.query.filter_by(user_id=user_id)\
        .order_by(ChatHistory.created_at.desc()).limit(limit).all()
