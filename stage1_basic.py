import os
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-20b",
)

messages = [
    ("system", "You are a helpful meeting assistant."),
    ("human", "What is 2+2?")
]

response = model.invoke(messages)
print(response.content)