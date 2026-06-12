import logging

from fastapi import APIRouter, HTTPException

from app.models.issue_models import (
    ClaudeIssueAnalysisResponse,
    IssueRequest,
    IssueResponse,
)
from app.services.claude_service import ClaudeService
from app.services.issue_service import classify_issue

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/issues", tags=["Issues"])


@router.post("/classify", response_model=IssueResponse)
def classify_issue_endpoint(request: IssueRequest):
    logger.info("Received classification request")
    try:
        result = classify_issue(request.issue_text)
        return result
    except Exception as error:
        logger.error("Classification failed: %s", str(error))
        raise HTTPException(status_code=500, detail="Failed to classify issue. Please try again.") from error


@router.post("/analyze-with-claude", response_model=ClaudeIssueAnalysisResponse)
def analyze_issue_with_claude(request: IssueRequest):
    logger.info("Received Claude analysis request")
    try:
        claude_service = ClaudeService()
        return claude_service.analyze_issue(request.issue_text)
    except Exception as error:
        logger.error("Claude analysis failed: %s", str(error))
        raise HTTPException(status_code=500, detail="Failed to analyze issue. Please try again.") from error
