from pydantic import BaseModel, Field, validator
from typing import List, Optional, Any, Dict

# UserInfo matches expected personalization fields in the PDF
class UserInfo(BaseModel):
    user_id: str
    name: Optional[str] = None
    grade_level: Optional[str] = None
    mastery_level_summary: Optional[str] = None
    learning_style_summary: Optional[str] = None
    emotional_state_summary: Optional[str] = None

class ChatTurn(BaseModel):
    role: str
    content: str

# Tool-specific input schemas
class NoteMakerInput(BaseModel):
    topic: str
    subject: Optional[str] = None
    target_grade_level: Optional[str] = None
    desired_depth: Optional[str] = Field(default="medium", description="shallow/medium/deep")
    note_taking_style: Optional[str] = None
    include_examples: Optional[bool] = False

class FlashcardInput(BaseModel):
    topic: str
    count: int = Field(ge=1, le=200)
    difficulty: Optional[str] = Field(default="medium")
    include_answers: Optional[bool] = True

class ConceptExplainerInput(BaseModel):
    concept: str
    audience_level: Optional[str] = Field(default="undergrad")
    focus_points: Optional[List[str]] = None

class OrchestrateRequest(BaseModel):
    user_info: UserInfo
    chat_history: List[ChatTurn]
    message: str

class OrchestrateResponse(BaseModel):
    status: str
    data: Optional[Any]
    missing_params: Optional[List[str]] = []
    inferred: Optional[Dict[str, Any]] = {}

class ErrorResponse(BaseModel):
    status: str = "error"
    error_code: Optional[str] = None
    details: Optional[Any] = None
