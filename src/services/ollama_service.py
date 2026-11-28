
import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen3.5:2b-q4_K_M"


def generate_ai_response(user_question):
    """Generate an answer using the local Ollama model."""

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": f"""
                    You are InterviewCoach, an AI assistant for IT job interview preparation.

                    Answer IT interview-related questions using simple language.
                    Keep answers concise and helpful.
                    Do not answer unrelated questions.

                    User question: {user_question}
                    """
            }
        ],
        "think": False,
        "stream": False,
        "options": {
            "num_predict": 200
        }
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        return result["message"]["content"].strip()

    except requests.exceptions.RequestException as error:
        print(f"Ollama connection error: {error}")
        return "Sorry, I am unable to generate a response right now."