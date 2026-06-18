from modules.gemini_config import model

def generate_summary(text):

    prompt = f"""
    Summarize the following notes.

    Make it:
    - Easy to understand
    - Important points only
    - Exam preparation friendly

    Notes:
    {text}
    """

    response = model.generate_content(prompt)

    return response.text