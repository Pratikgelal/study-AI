import json
from groq import Groq
from flask import current_app
from app.constants import AI_MODEL, AI_TEMPERATURE, AI_MAX_TOKENS


def get_client():
    return Groq(api_key=current_app.config['OPENAI_API_KEY'])


def chat_completion(messages, max_tokens=AI_MAX_TOKENS, temperature=AI_TEMPERATURE):
    """Generic chat completion call."""
    client = get_client()
    response = client.chat.completions.create(
        model=AI_MODEL,
        messages=messages,
        max_tokens=max_tokens,
        temperature=temperature
    )
    return response.choices[0].message.content.strip()


def summarize_text(text, style='short'):
    """Summarize text. style: 'short' | 'detailed'"""
    if style == 'short':
        instruction = (
            "Summarize the following study notes in 3-5 concise bullet points. "
            "Each point should capture a key concept. Use plain language."
        )
    else:
        instruction = (
            "Provide a detailed summary of the following study notes. "
            "Include: 1) Main topic overview, 2) Key concepts explained, "
            "3) Important details & examples, 4) Conclusion or takeaways. "
            "Format clearly with headings."
        )

    messages = [
        {"role": "system", "content": "You are an expert academic tutor who creates clear, precise study summaries."},
        {"role": "user", "content": f"{instruction}\n\n---\n{text[:6000]}"}
    ]
    return chat_completion(messages)


def generate_quiz(text, count=5, quiz_type='mcq'):
    """Generate quiz questions from text."""
    if quiz_type == 'mcq':
        format_instructions = """
Return ONLY a valid JSON array with this structure (no markdown, no extra text):
[
  {
    "type": "mcq",
    "question": "...",
    "options": ["A) ...", "B) ...", "C) ...", "D) ..."],
    "answer": "A",
    "explanation": "..."
  }
]"""
    elif quiz_type == 'short':
        format_instructions = """
Return ONLY a valid JSON array with this structure (no markdown, no extra text):
[
  {
    "type": "short",
    "question": "...",
    "answer": "..."
  }
]"""
    else:  # mixed
        format_instructions = """
Return ONLY a valid JSON array mixing MCQ and short-answer questions:
[
  {"type": "mcq", "question": "...", "options": ["A) ...", "B) ...", "C) ...", "D) ..."], "answer": "A", "explanation": "..."},
  {"type": "short", "question": "...", "answer": "..."}
]"""

    messages = [
        {"role": "system", "content": "You are an expert quiz creator. Return only valid JSON, no markdown."},
        {"role": "user", "content": (
            f"Generate exactly {count} quiz questions from the following notes.\n"
            f"{format_instructions}\n\n---\n{text[:6000]}"
        )}
    ]
    raw = chat_completion(messages, max_tokens=2048)
    raw = raw.strip().lstrip('```json').lstrip('```').rstrip('```').strip()
    return json.loads(raw)


def answer_question(question, context_text):
    """Answer a question based on provided notes context."""
    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful study assistant. Answer questions based ONLY on the provided study notes. "
                "If the answer is not in the notes, say so clearly. Be concise and educational."
            )
        },
        {
            "role": "user",
            "content": f"Study Notes:\n{context_text[:5000]}\n\n---\nQuestion: {question}"
        }
    ]
    return chat_completion(messages, max_tokens=600)
