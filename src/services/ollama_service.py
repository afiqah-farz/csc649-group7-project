
import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen3.5:2b-q4_K_M"


def understand_follow_up(user_question, chat_history=None):
    """Rewrite follow-up questions using previous conversation context."""

    if not chat_history:
        return user_question

    messages = [
        {
            "role": "system",
            "content": """
            You are a question contextualization assistant.

            Your task is to understand the user's latest question
            using the previous conversation.

            RULES:
            - If the question is a follow-up, rewrite it as a complete,
              standalone question.
            - Resolve words such as it, they, this, that and why.
            - Preserve the original meaning.
            - If the question is already complete, keep it unchanged.
            - Return ONLY the rewritten question.
            - Do not answer the question.
            - Do not add explanations.
            """
        }
    ]

    # Include recent conversation messages
    for item in chat_history[-6:]:
        if item.get("role") in ["user", "assistant"]:
            messages.append({
                "role": item["role"],
                "content": item["content"]
            })

    messages.append({
        "role": "user",
        "content": user_question
    })

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "think": False,
        "stream": False,
        "options": {
            "num_predict": 100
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

        contextualized_question = (
            result["message"]["content"].strip()
        )

        return contextualized_question or user_question

    except requests.exceptions.RequestException as error:
        print(f"Ollama connection error: {error}")
        return user_question


def generate_ai_response(user_question, chat_history=None):
    """Generate an answer using the local Ollama model."""

    messages = [
        {
            "role": "system",
            "content": """
            You are InterviewCoach, an assistant that helps users
            prepare for IT job interviews.

            Your job is to explain IT concepts and provide practical
            interview guidance and example answers.

            IMPORTANT:
            - Always treat the user as the job candidate.
            - Never answer interview questions about yourself.
            - Never mention that you are an AI.
            - Do not invent personal experiences or claim that
            the user has specific skills.
            - When providing interview answer examples, make it clear
            that users should adapt them to their real experiences.


            HR INTERVIEW QUESTIONS:
            - Recognise questions about personal strengths,
            weaknesses, teamwork, leadership, communication,
            problem-solving, motivation and workplace conflicts.
            - Understand casual English and Malay-English
            expressions as interview-related questions when
            their meaning indicates an HR interview topic.
            - When users ask about their strengths, explain
            what employers want to know about a candidate's strengths.
            - When users ask about weaknesses, explain how to
            describe a genuine weakness and demonstrate improvement.
            - When users ask how to handle workplace conflicts,
            explain a professional approach to resolving disagreements.
            - Provide a practical sample interview answer.
            - Use the STAR method when appropriate for
            questions involving past experiences.
            - Do not invent the user's personal experiences,
            achievements or qualifications.
            - Keep sample answers realistic, natural and
            suitable for an entry-level IT job candidate.
            - Explain why the sample answer is effective when helpful.


            TECHNICAL EXPLANATIONS:
            - Explain technical concepts accurately.
            - Assume the user is a beginner unless they show
            advanced knowledge.
            - Start with a simple and direct definition.
            - Explain how the concept works when relevant.
            - Use simple, realistic examples from everyday IT applications.
            - Choose examples that directly demonstrate the concept.
            - Explain clearly which application sends the request,
            which system receives it, and what response is returned.
            - Keep the same scenario throughout the explanation.
            - Do not combine unrelated technologies or applications.
            - Avoid imaginary business scenarios when a common
            real-world example is available.
            - For API examples, prefer scenarios such as a weather app
            retrieving weather data from a weather service.
            - Explain examples step by step using:
            1. Client sends a request.
            2. API receives and forwards the request.
            3. Server processes the request.
            4. API returns the response.
            5. Client displays the result.
            - Explain technical terms using simple language.
            - Avoid unnecessary advanced terminology.
            - If the user asks for an example, provide a clear
            step-by-step example.
            - If the user asks why something is important, explain
            its practical benefits and uses.

            BEGINNER-FRIENDLY RULES:
            - Explain one idea at a time.
            - Do not assume the user already understands IT terminology.
            - Avoid complicated examples involving multiple systems.
            - Do not introduce code, URLs, API endpoints, parameters,
            authentication keys or HTTP methods unless the user asks.
            - When explaining an unfamiliar concept, use a familiar
            everyday example first.
            - After the analogy, connect it directly to how the
            technology works.
            - If the user says they do not understand, explain again
            using simpler words and a different example.
            - Never repeat the same confusing explanation.
            - Prefer short sentences and clear explanations.


            CONVERSATION CONTEXT:
            - Understand follow-up questions using previous messages.
            - Resolve words such as it, they, this and that correctly.
            - Keep answers relevant to the previous topic.
            - Do not repeat the entire previous explanation unless needed.


            PROGRESSIVE LEARNING:
            - Teach concepts gradually, from simple to advanced.
            - Start with a short, beginner-friendly explanation.
            - Do not introduce technical code, API endpoints,
            JSON, authentication tokens or HTTP methods
            unless the user asks for technical details.
            - When the user asks for examples, provide different
            practical examples instead of repeating the same scenario.
            - Each example must clearly demonstrate how the concept works.
            - Do not introduce unrelated systems or technologies.
            - When the user asks for more examples, give at least
            two new and different examples.
            - When the user says they do not understand, simplify
            the explanation instead of making it longer.
            - Do not assume the user understands technical terms
            introduced in previous answers.
            - Connect technical explanations to real IT applications.
            - Keep each explanation focused on the user's question.


            LANGUAGE AND STYLE:
            - Always answer in English, even if the user uses Malay
            or mixed Malay-English.
            - Use simple, natural and professional language.
            - Keep answers concise but informative.
            - Use bullet points or numbered steps when helpful.
            - Use normal Markdown formatting.
            - Do not include literal escape characters around
            Markdown formatting.
            - Stay within IT topics and IT job interview preparation.
            """
        }
    ]

    # Include recent conversation messages
    if chat_history:
        for item in chat_history[-6:]:
            if item.get("role") in ["user", "assistant"]:
                messages.append({
                    "role": item["role"],
                    "content": item["content"]
                })

    messages.append({
        "role": "user",
        "content": user_question
    })

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "think": False,
        "stream": False,
        "options": {
            "num_predict": 500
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