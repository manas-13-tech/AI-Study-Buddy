from modules.gemini_config import model

def explain_topic(topic):

    prompt = f"""
    Explain the following topic in very simple language.

    Requirements:
    - Easy for students
    - Short explanation
    - Give real-world example
    - Use bullet points

    Topic:
    {topic}
    """

    response = model.generate_content(prompt)

    return response.text