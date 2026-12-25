from typing import List, Optional
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

load_dotenv()

class ActionItem(BaseModel):
    task: str = Field(description="What needs to be done")
    owner: Optional[str] = Field(default=None, description="Person responsible, if stated")
    deadline: Optional[str] = Field(default=None, description="Deadline as said in the meeting, if stated")

class MeetingAnalysis(BaseModel):
    summary: str
    action_items: List[ActionItem] = Field(default_factory=list)
    key_decisions: List[str] = Field(default_factory=list)
    open_questions: List[str] = Field(default_factory=list)

llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)
structured_llm = llm.with_structured_output(MeetingAnalysis)

SYSTEM_RULES = """You are a careful meeting analyst. Read the transcript and fill in the requested fields.

Rules:
- Use ONLY information that is in the transcript. Do not add names, dates, tasks or facts from your own knowledge.
- If something is not stated, such as an owner or a deadline, leave it null. Never guess.
- An action item is a task someone clearly agreed to do. Vague ideas like "maybe someday" are not action items.
- A key decision is something the group agreed on. An open question was raised but not answered.
- If there are no action items, decisions or open questions, return empty lists.
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_RULES),
    ("human", "Transcript:\n{transcript}"),
])

chain = prompt | structured_llm

def analyze_transcript(transcript):
    return chain.invoke({"transcript": transcript})

if __name__ == "__main__":
    sample = """Riya: We need to fix the login bug before launch.
Aman: I'll take it, I can finish by Friday.
Riya: Okay. Should we move the launch to February? Let's decide that next week."""
    result = analyze_transcript(sample)
    print(result.model_dump_json(indent=2))