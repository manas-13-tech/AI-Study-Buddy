from modules.gemini_config import model

def generate_quiz(text):

    prompt = f"""
    Generate 10 MCQs from the notes.

    Requirements:
    - Medium difficulty
    - Suitable for college students
    - 4 options each
    - Mention correct answer
    - Cover important concepts

    Notes:
    {text}
    """

    response = model.generate_content(prompt)

    return response.text