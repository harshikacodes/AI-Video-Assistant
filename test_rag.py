from pathlib import Path
from core.transcriber import transcribe_audio
from core.rag import build_vector_store, search

# transcribing is slow, so save the text once and reuse it
cache = Path("downloads/Procrastination.txt")
if cache.exists():
    text = cache.read_text(encoding="utf-8")
else:
    text = transcribe_audio("downloads/Procrastination.wav")["text"]
    cache.write_text(text, encoding="utf-8")

db = build_vector_store(text)
print("Chunk stored:", db._collection.count())

questions = [
    "why do people keep putting things off?",
    "how can I start when I don't feel like it?",
    "what is the capital of France?"
]

for q in questions:
    print("\n=== QUESTION:", q)
    for chunk in search(db, q, k=3):
        print(chunk[:300])
        print("-----")