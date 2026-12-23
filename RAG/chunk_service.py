from langchain_text_splitters import RecursiveCharacterTextSplitter


text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100,
    length_function=len,
    is_separator_regex=False,
)


def split(text: str) -> list[str]:

    chunks = text_splitter.split_text(text)

    return chunks
#Finally after working for almost 20 days, I came to RAG.