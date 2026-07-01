from app.search import search_assessments

ROLES = [
    "java",
    "python",
    "developer",
    "engineer",
    "manager",
    "sales",
    "analyst",
    "tester",
    "qa",
    "backend",
    "frontend",
    "full stack",
    "software"
]


def analyze_user_message(message):
    message = message.lower()

    # Handle comparison requests
    if (
    "compare" in message
    or "difference" in message
    or " vs " in message
):
        return {
            "reply": "OPQ32r is a personality assessment that measures workplace behavioral preferences, while technical assessments such as Java 8 (New) evaluate job-specific programming knowledge and skills.",
            "recommendations": [],
            "end": False
        }

    # Ask for clarification if no role/skill is mentioned
    if not any(role in message for role in ROLES):
        return {
            "reply": "What role are you hiring for? Please mention the job title or required skills.",
            "recommendations": [],
            "end": False
        }

    results = search_assessments(message)

    if results:
        return {
            "reply": f"I found {len(results)} matching SHL assessments.",
            "recommendations": results,
            "end": True
        }

    return {
        "reply": "I couldn't find an exact match in the SHL catalog.",
        "recommendations": [],
        "end": False
    }