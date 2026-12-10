
# Developer Manual
## Mental Wellness Crisis Response SOP Pipeline

### 1. Technology Stack

- Python 3.12
- Pydantic
- Google Gemini API
- python-dotenv
- Pytest

### 2. Project Structure

    mental-wellness-sop-pipeline/
    |
    |-- agents/
    |   |-- intake_agent.py
    |   |-- risk_assessment_agent.py
    |   |-- safety_agent.py
    |   |-- response_agent.py
    |
    |-- providers/
    |   |-- base.py
    |   |-- mock_provider.py
    |   |-- gemini_provider.py
    |   |-- factory.py
    |
    |-- workflows/
    |   |-- crisis_pipeline.py
    |
    |-- schemas/
    |   |-- scenario.py
    |
    |-- knowledge_base/
    |   |-- source_register.md
    |   |-- escalation_policy.md
    |
    |-- tests/
    |-- docs/
    |-- ai_interaction_log/
    |-- main.py
    |-- config.py
    |-- requirements.txt
    |-- .env.example
    |-- README.md

### 3. Architecture

The application follows a sequential multi-agent architecture.

Input Scenario
    |
    v
Intake Agent
    |
    v
Risk Assessment Agent
    |
    v
Safety Review Agent
    |
    v
Response Generation Agent
    |
    v
Structured Output

### 4. Provider Abstraction

BaseProvider defines the common generate() interface.

MockProvider:
- Provides deterministic responses.
- Does not require credentials.
- Supports offline testing.

GeminiProvider:
- Calls Google's Gemini API.
- Uses structured JSON output.
- Requires an API key.

Provider selection is managed by providers/factory.py.

### 5. Agent Responsibilities

**IntakeAgent**
- Accepts validated Scenario objects.
- Sends scenario details to the provider.

**RiskAssessmentAgent**
- Detects predefined warning phrases.
- Does not perform clinical assessment.
- Always requires human review.

**SafetyAgent**
- Reviews the detected signals.
- Prevents automated clearance.

**ResponseAgent**
- Produces a suggested response.
- Requires human approval before communication.

### 6. Data Validation

Pydantic validates scenario inputs.

Fields:
- scenario_id
- message
- source
- consent_to_contact
- location_known

Only synthetic scenarios are accepted by the schema.

### 7. Testing

Run:

    python -m pytest -q

Tests cover:
- Mock provider behavior.
- Provider factory.
- Scenario validation.
- Urgent warning-signal detection.
- Human-review requirements.
- Pipeline output.

### 8. Configuration

Environment variables:

    LLM_PROVIDER=mock
    GEMINI_API_KEY=
    GEMINI_MODEL=gemini-2.5-flash

Do not commit .env or API credentials.

### 9. Known Limitations

- Phrase matching is not clinically validated.
- Context and language variations may be missed.
- Gemini output requires validation and human review.
- No database or authentication layer is implemented.
- No actual emergency escalation integration exists.

### 10. Future Improvements

- Add a structured, clinically approved rubric.
- Add human reviewer authentication and audit logs.
- Add robust input and output validation.
- Add secure data retention controls.
- Add integration tests for provider failures.
- Add an approved human escalation interface.

### 11. Safety Principle

The system is decision-support demonstration software only.

It must never independently diagnose, determine safety, or replace trained human judgment.
