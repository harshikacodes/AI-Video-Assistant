from pathlib import Path
from core.rag import build_vector_store
from core.chat import build_rag_chain, ask

text = Path("downloads/Procrastination.txt").read_text(encoding="utf-8")
db = build_vector_store(text)
chain = build_rag_chain(db)

questions = [
    "Why do people put off important tasks?",
    "What does the speaker suggest doing to get started?",
    "What is the main message of the talk?",
    # not in the talk
    "What is the capital of France?",
    "How much budget was approved for the project?",
]

for q in questions:
    print("\nQ:", q)
    print("A:", ask(chain, q))