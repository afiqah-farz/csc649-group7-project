from src.services.ollama_service import generate_ai_response

question = "How do I cook fried rice?"

print("Testing Ollama...")
print("Question:", question)

answer = generate_ai_response(question)

print("\nOllama Response:")
print(answer)