from pathlib import Path
import pandas as pd
from src.services.ollama_service import (
    generate_ai_response,
    understand_follow_up
)
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SIMILARITY_THRESHOLD = 0.5

# Get the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Locate the interview dataset
DATASET_PATH = PROJECT_ROOT / "data" / "interview_it_questions.csv"


def load_dataset():
    """Load interview questions and answers from the CSV file."""

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATASET_PATH}"
        )

    df = pd.read_csv(DATASET_PATH)

    # Check that the CSV contains the required columns
    required_columns = ["Question", "Answer"]

    if not all(column in df.columns for column in required_columns):
        raise ValueError(
            "CSV must contain 'Question' and 'Answer' columns."
        )

    return df

def find_best_match(user_question, df):
    """Find the dataset question most similar to the user's question."""

    questions = df["Question"].tolist()

    # Convert questions into numerical representations
    vectorizer = TfidfVectorizer(stop_words="english")
    question_vectors = vectorizer.fit_transform(
        questions + [user_question]
    )

    # Compare user question with dataset questions
    similarities = cosine_similarity(
        question_vectors[-1],
        question_vectors[:-1]
    )[0]

    # Find question with highest similarity
    best_index = similarities.argmax()
    best_score = similarities[best_index]

    #reject if week match
    if best_score < SIMILARITY_THRESHOLD:
        return None

    return {
        "question": questions[best_index],
        "answer": df.iloc[best_index]["Answer"],
        "score": float(best_score)
    }

def is_in_scope(user_question):
    """Check whether a question relates to IT job interview preparation."""

    scope_keywords = [
        #Common HR question
        "tell me about yourself", "introduce yourself",
        "why should we hire you", "why do you want this job",
        "why do you want to work", "where do you see yourself",
        "what motivates you", "what are your goals", "weakness",
        "handle conflict", "strength", "work under pressure",

         # Casual English and Malay-English
        "how to answer", "how do i answer",
        "how to handle", "macam mana",
        "bagaimana", "apa", "kenapa",
        "macam mana nak", "cara nak", "nak jawab",

        # Interview and career topics
        "interview", "job", "career", "resume", "cv",
        "recruiter", "salary", "strength", "weakness",
        "teamwork", "leadership", "communication",
        "experience", "project", "deadline", "work",

        # IT and technical topics
        "programming", "coding", "software", "hardware",
        "database", "api", "network", "cybersecurity",
        "computer", "technology", "developer", "testing",
        "debugging", "python", "java", "web development",
        "system", "technical", "sql", "ai", "cloud", 
        "computing", "data science", "machine learning", 
        "artificial intelligence", "operating system", 
        "mobile application", "information technology", 
        "computer vision", "web application", "frontend",
        "backend", "fullstack", "git", "github", "online shopping", "e-commerce", "ecommerce",
        "behind the scenes", "how does it work",
        "how it works", "web application",
        "mobile app", "payment system", "website", "application",
    ]

    question = user_question.lower()

    return any(keyword in question for keyword in scope_keywords)

def get_dataset_response(user_question, df):
    """Decide whether to use the dataset, AI, or reject the question."""

    match = find_best_match(user_question, df)

    # If a good dataset match is found
    if match is not None:
        return {
            "source": "dataset",
            "answer": match["answer"],
            "score": match["score"]
        }

    # If no dataset match, check the question's scope
    if is_in_scope(user_question):
        return {
            "source": "ai",
            "answer": None,
            "score": None
        }

    # If the question is unrelated
    return {
        "source": "out_of_scope",
        "answer": "Sorry, I can only help with IT job interview preparation. Please ask me something related to IT interviews.",
        "score": None
    }

def get_chatbot_response(user_question, df, chat_history=None):
    """Connect RAG with Ollama to generate the final chatbot response."""

    # Understand follow-up questions using conversation history
    contextualized_question = understand_follow_up(
        user_question,
        chat_history
    )

    # Search the dataset using the contextualized question
    result = get_dataset_response(contextualized_question, df)

    # Return dataset answer
    if result["source"] == "dataset":
        return result

    # Generate AI answer using Ollama
    elif result["source"] == "ai":
        result["answer"] = generate_ai_response(
            user_question,
            chat_history
        )
        return result

    # Reject unrelated questions
    return result