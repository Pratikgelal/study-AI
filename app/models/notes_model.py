from datetime import datetime
from app import db


class Note(db.Model):
    __tablename__ = 'notes'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(255), nullable=False)
    file_path = db.Column(db.String(500), nullable=True)
    extracted_text = db.Column(db.Text, nullable=True)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    quizzes = db.relationship('Quiz', backref='note', lazy=True, cascade='all, delete-orphan')

    def word_count(self):
        if self.extracted_text:
            return len(self.extracted_text.split())
        return 0

    def preview(self, chars=200):
        if self.extracted_text:
            text = self.extracted_text[:chars]
            return text + '...' if len(self.extracted_text) > chars else text
        return ''

    def __repr__(self):
        return f'<Note {self.title}>'
