from typing import List, Optional
from pydantic import BaseModel, Field

class ActionItem(BaseModel):
    task: str
    owner: Optional[str] = None
    deadline: Optional[str] = None

class MeetingAnalysis(BaseModel):
    summary: str
    action_items: List[ActionItem] = Field(default_factory=list)
    