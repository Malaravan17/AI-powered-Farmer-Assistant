from loader import load_pdf
from chunk_service import split
from embedding_service import get_embedding


text = load_pdf(r"C:\Users\malar\Downloads\Resume.pdf")

chunks = split(text)

embedding = get_embedding(chunks[0])

print(type(embedding))

print(len(embedding))

print(embedding[:10])
#Testing effectively in all possible ways.