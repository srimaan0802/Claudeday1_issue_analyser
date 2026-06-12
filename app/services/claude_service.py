import json
import logging
import os
from typing import Any

from anthropic import Anthropic

logger = logging.getLogger(__name__)


class ClaudeService:
    def __init__(self) -> None:
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY is missing")

        self.client = Anthropic(api_key=api_key)
        self.model = os.getenv("CLAUDE_MODEL")
        if not self.model:
            raise ValueError("CLAUDE_MODEL is missing from environment")

    def analyze_issue(self, issue_text: str) -> dict[str, Any]:
        system_prompt = """
        You are an AI issue analysis assistant.
        Analyze the business issue and return only valid JSON.

        JSON fields:
        - category: billing | access | performance | data_sync | general
        - priority: low | medium | high
        - possible_root_cause: string
        - recommended_action: string
        - needs_human_review: boolean
        - confidence_score: float between 0.0 and 1.0

        Do not include markdown.
        Do not include explanation outside JSON.
        """

        user_prompt = f"""
        Analyze this issue:

        {issue_text}
        """

        message = self.client.messages.create(
            model=self.model,
            max_tokens=700,
            system=system_prompt,
            messages=[
                {
                    "role": "user",
                    "content": user_prompt
                }
            ]
        )

        response_text = message.content[0].text

        try:
            parsed = json.loads(response_text)
        except json.JSONDecodeError as error:
            logger.error("Claude returned invalid JSON")
            raise ValueError("Claude returned invalid JSON response") from error

        required_fields = {"category", "priority", "possible_root_cause", "recommended_action", "needs_human_review", "confidence_score"}
        missing = required_fields - parsed.keys()
        if missing:
            logger.error("Claude response missing fields: %s", missing)
            raise ValueError(f"Claude response missing required fields: {missing}")

        return parsed
