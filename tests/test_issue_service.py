from app.services.issue_service import classify_issue
from app.models.issue_models import ClaudeIssueAnalysisResponse


def test_payment_issue_category_is_billing():
    result = classify_issue("I have a problem with my payment")
    assert result["category"] == "billing"


def test_payment_issue_priority_is_high():
    result = classify_issue("I have a problem with my payment")
    assert result["priority"] == "high"


def test_login_issue_category_is_access():
    result = classify_issue("I cannot login to my account")
    assert result["category"] == "access"


def test_performance_issue_category_is_performance():
    result = classify_issue("The app is very slow today")
    assert result["category"] == "performance"


def test_unknown_issue_category_is_general():
    result = classify_issue("Something is not working right")
    assert result["category"] == "general"


def test_unknown_issue_priority_is_low():
    result = classify_issue("Something is not working right")
    assert result["priority"] == "low"


def test_data_sync_issue_category_is_data_sync():
    result = classify_issue("My data is not syncing properly")
    assert result["category"] == "data_sync"


def test_data_sync_issue_priority_is_medium():
    result = classify_issue("My data is not syncing properly")
    assert result["priority"] == "medium"


def test_mismatch_triggers_data_sync():
    result = classify_issue("There is a mismatch in the records")
    assert result["category"] == "data_sync"


def test_stale_data_triggers_data_sync():
    result = classify_issue("The dashboard is showing stale data")
    assert result["category"] == "data_sync"


def test_not_updated_triggers_data_sync():
    result = classify_issue("The report has not updated since yesterday")
    assert result["category"] == "data_sync"


def test_claude_response_has_confidence_score():
    data = {
        "category": "billing",
        "priority": "high",
        "possible_root_cause": "Payment gateway failure",
        "recommended_action": "Check payment logs",
        "needs_human_review": True,
        "confidence_score": 0.85,
    }
    response = ClaudeIssueAnalysisResponse(**data)
    assert response.confidence_score == 0.85


def test_confidence_score_is_between_0_and_1():
    data = {
        "category": "access",
        "priority": "medium",
        "possible_root_cause": "Wrong credentials",
        "recommended_action": "Reset password",
        "needs_human_review": False,
        "confidence_score": 0.92,
    }
    response = ClaudeIssueAnalysisResponse(**data)
    assert 0.0 <= response.confidence_score <= 1.0
