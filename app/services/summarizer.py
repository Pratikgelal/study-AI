from app.ai_service import summarize_text


def get_summary(text, style='short'):
    """
    Generate a summary of the given text.
    style: 'short' returns bullet points, 'detailed' returns structured summary.
    """
    if not text or len(text.strip()) < 50:
        return "Not enough text to summarize."
    return summarize_text(text, style=style)
