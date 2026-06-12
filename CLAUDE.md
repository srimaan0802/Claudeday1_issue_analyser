# Project Instructions

## Tech Stack
- Python FastAPI
- Pydantic models
- Pytest for testing
- Claude API for AI features

## Architecture Rules
- Keep route handlers thin.
- Put business logic inside service classes or service functions.
- Do not put database or AI API logic directly inside route files.
- Use clean folder structure: routes, services, models, utils.

## Code Quality Rules
- Add type hints for all new functions.
- Use clear function names.
- Add proper exception handling.
- Avoid large functions.
- Avoid duplicate logic.

## Testing Rules
- Add pytest tests for new business logic.
- When fixing bugs, add or update tests first.
- Do not weaken existing tests just to make them pass.

## Security Rules
- Never hardcode API keys.
- Never commit .env files.
- Do not log secrets, passwords, tokens, or full sensitive customer messages.

## AI Integration Rules
- Claude API calls must stay inside service layer.
- Prompts should request structured JSON when the API expects structured output.
- Validate and parse Claude responses safely.
- Do not blindly trust model output.
