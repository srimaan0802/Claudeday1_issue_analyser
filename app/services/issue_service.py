import logging

logger = logging.getLogger(__name__)

def classify_issue(issue_text: str) -> dict[str, str]:
    text = issue_text.lower()

    if "payment" in text or "invoice" in text:
        category = "billing"
        priority = "high"
        recommendation = "Check payment status and billing records."
    elif "login" in text or "password" in text:
        category = "access"
        priority = "medium"
        recommendation = "Verify user credentials and account access."
    elif "slow" in text or "performance" in text:
        category = "performance"
        priority = "medium"
        recommendation = "Check system metrics and recent deployments."
    elif "sync" in text or "mismatch" in text or "stale data" in text or "not updated" in text:
        category = "data_sync"
        priority = "medium"
        recommendation = "Check data pipeline and sync logs for failures."
    else:
        category = "general"
        priority = "low"
        recommendation = "Review the issue manually."

    logger.info("Classification result | category=%s | priority=%s", category, priority)

    return {
        "category": category,
        "priority": priority,
        "recommendation": recommendation
    }
 