from app.ai_service import generate_quiz


def create_quiz(text, count=5, quiz_type='mcq'):
    """
    Generate quiz questions from extracted note text.
    Returns a list of question dicts.
    """
    if not text or len(text.strip()) < 100:
        return []
    return generate_quiz(text, count=count, quiz_type=quiz_type)
