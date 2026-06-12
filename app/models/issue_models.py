from pydantic import BaseModel, Field

class IssueRequest(BaseModel):
    issue_text: str = Field(..., min_length=10, max_length=2000)

class IssueResponse(BaseModel):
    category: str
    priority: str
    recommendation: str
        
class ClaudeIssueAnalysisResponse(BaseModel):
    category: str
    priority: str
    possible_root_cause: str
    recommended_action: str
    needs_human_review: bool
    confidence_score: float = Field(..., ge=0.0, le=1.0)

