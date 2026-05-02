from pydantic import BaseModel, Field
from typing import Optional, List
from enum import Enum

class IntentType(str, Enum):
    VOTER_REGISTRATION = "voter_registration"
    VOTING_PROCESS     = "voting_process"
    CHECK_ELIGIBILITY  = "check_eligibility"
    LOST_VOTER_ID      = "lost_voter_id"
    ELECTION_TIMELINE  = "election_timeline"
    FIND_BOOTH         = "find_booth"
    CHECK_REGISTRATION = "check_registration"
    NAME_NOT_IN_ROLL   = "name_not_in_roll"
    GENERAL_FAQ        = "general_faq"
    UNDERAGE_QUERY     = "underage_query"
    UNKNOWN            = "unknown"

class UserContext(BaseModel):
    age:           Optional[int]  = Field(None, ge=0, le=120)
    state:         Optional[str]  = None
    is_registered: Optional[bool] = None
    session_id:    Optional[str]  = None

class ChatRequest(BaseModel):
    message:              str                  = Field(..., min_length=1, max_length=500)
    context:              Optional[UserContext] = None
    conversation_history: Optional[List[dict]] = []

class ChatResponse(BaseModel):
    reply:          str
    intent:         str
    workflow_steps: Optional[List[dict]] = None
    sources:        Optional[List[str]]  = None
    quick_actions:  Optional[List[str]]  = None
    confidence:     Optional[float]      = None

class EligibilityResponse(BaseModel):
    eligible:   bool
    reason:     str
    next_steps: Optional[List[str]] = None
