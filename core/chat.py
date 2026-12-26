from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

SYSTEM_RULES = """You answer questions about a meeting or talk using ONLY the context provided.

Rules:
- Use only information in the context. Do not use outside knowledge.
- If the context does not contain the answer, reply exactly: "I couldn't find that in the transcript."
- Keep answers short and direct. Do not invent names, dates or numbers.
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_RULES),
    ("human", "Context:\n{context}\n\nQuestion: {question}")
])

def format_docs(docs):
    return "\n\n".join(d.page_content for d in docs)

def build_rag_chain(db, k: int = 4):
    retriever = db.as_retriever(search_kwargs={"k": k})
    return (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )


def ask(chain, question: str) -> str:
    if not question or not question.strip():
        raise ValueError("Question is empty")
    return chain.invoke(question)