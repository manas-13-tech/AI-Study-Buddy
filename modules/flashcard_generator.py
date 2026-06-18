from modules.gemini_config import model

def generate_flashcards(text):

    prompt = f"""
    Generate 15 flashcards from the notes.

    Format:

    Question: ...
    Answer: ...

    Make them suitable for exam revision.

    Notes:
    {text}
    """

    response = model.generate_content(prompt)

    return response.text