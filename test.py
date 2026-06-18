from modules.gemini_config import model

response = model.generate_content(
    "What is Artificial Intelligence?"
)

print(response.text)