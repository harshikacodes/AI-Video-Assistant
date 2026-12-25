from typing import List, Optional
from pydantic import BaseModel, Field

class ActionItem(BaseModel):
    task: str = Field(description="What needs to be done")
    owner: Optional[str] = Field(default=None, description="Person responsible, if stated")
    deadline: Optional[str] = Field(default=None, description="Deadline as said in the meeting, if stated")

class MeetingAnalysis(BaseModel):
    summary: str
    action_items: List[ActionItem] = Field(default_factory=list)
    key_decisions: List[str] = Field(default_factory=list)
    open_questions: List[str] = Field(default_factory=list)