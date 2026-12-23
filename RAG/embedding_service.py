from google import genai

from config.settings import GEMINI_API_KEY


client = genai.Client(api_key=GEMINI_API_KEY)


EMBEDDING_MODEL = "text-embedding-004"


def generate_embedding(text: str) -> list[float]:
    """
    Generate an embedding vector for a piece of text.
    """

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text
    )

    return response.embeddings[0].values