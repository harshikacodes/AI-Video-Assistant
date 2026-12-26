from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from functools import lru_cache

splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)

@lru_cache(maxsize=1)
def get_embeddings():
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def build_vector_store(transcript: str):
    if not transcript or not transcript.strip():
        raise ValueError("Transcript is empty")
    chunks = splitter.split_text(transcript)
    return Chroma.from_texts(chunks, get_embeddings())

def search(db, question: str, k: int=4):
    docs = db.similarity_search(question, k=k)
    return [d.page_content for d in docs]
