import sys
from pathlib import Path

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.services.ollama_service import generate_ai_response

question = "How would you explain an API in an IT interview?"

print("Testing Ollama...")
print("Question:", question)

answer = generate_ai_response(question)

print("\nOllama Response:")
print(answer)