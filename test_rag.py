from unittest.mock import patch
from google.genai.errors import APIError
import rag_service


# Simulate Gemini rate limit error

error = APIError(
    429,
    {
        "error": {
            "code": 429,
            "message": "Rate limit exceeded",
            "status": "RESOURCE_EXHAUSTED"
        }
    }
)


with patch(
    "rag_service._generate_answer",
    side_effect=error
):

    answer = rag_service.generate_answer(
        "What is the price of AC-200?"
    )

    print("Response:", answer)

    assert "API usage limit reached" in answer

    print("Rate limit test PASSED")