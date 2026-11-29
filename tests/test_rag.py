import sys
from pathlib import Path

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.services.rag import (
    load_dataset,
    find_best_match,
    get_dataset_response
)

# Load the interview dataset
df = load_dataset()

print("Dataset loaded successfully!")
print(f"Total questions: {len(df)}")

# Questions to test
test_questions = [
    "What is the difference between Git and GitHub?",
    "What is the difference between frontend and backend development?",
    "Explain what an API is.",
    "How do you handle conflicts in a team?",
    "What are your strengths?"
]

print("\n========== RAG MATCHING TEST ==========")

for question in test_questions:
    result = find_best_match(question, df)

    print(f"\nUser Question: {question}")

    if result:
        print(f"Matched Question: {result['question']}")
        print(f"Similarity Score: {result['score']:.4f}")
    else:
        print("No matching question found.")

# Test scope detection
scope_test_questions = [
    "apa strength eh?",
    "my weakness?",
    "macam mana nak handle conflict?",
    "What is the weather today?"
]

print("\n========== SCOPE DETECTION TEST ==========")

for question in scope_test_questions:
    result = get_dataset_response(question, df)

    print(f"\nUser Question: {question}")
    print(f"Source: {result['source']}")

# Investigate incorrect matching
question = "What is the difference between frontend and backend development?"

print("\n========== MATCHING INVESTIGATION ==========")

questions = df["Question"].tolist()

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

vectorizer = TfidfVectorizer(stop_words="english")

vectors = vectorizer.fit_transform(
    questions + [question]
)

scores = cosine_similarity(
    vectors[-1],
    vectors[:-1]
)[0]

# Display the five highest similarity scores
top_indices = scores.argsort()[-5:][::-1]

for index in top_indices:
    print(f"\nScore: {scores[index]:.4f}")
    print(f"Question: {questions[index]}")

# Test correct Git vs GitHub matching
question = "What is the difference between Git and GitHub?"

print("\n========== STOP WORDS TEST ==========")

questions = df["Question"].tolist()

vectorizer = TfidfVectorizer(stop_words="english")

vectors = vectorizer.fit_transform(
    questions + [question]
)

scores = cosine_similarity(
    vectors[-1],
    vectors[:-1]
)[0]

best_index = scores.argmax()

print(f"User Question: {question}")
print(f"Matched Question: {questions[best_index]}")
print(f"Similarity Score: {scores[best_index]:.4f}")


from src.services.rag import get_chatbot_response

# Test complete chatbot responses
test_questions = [
    "What is the difference between Git and GitHub?",
    "apa strength eh?",
    "What is the weather today?"
]

print("\n========== FULL CHATBOT TEST ==========")

for question in test_questions:
    result = get_chatbot_response(question, df)

    print(f"\nUser Question: {question}")
    print(f"Source: {result['source']}")
    print(f"Chatbot Answer: {result['answer']}")