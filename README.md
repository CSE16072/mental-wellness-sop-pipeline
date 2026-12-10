
# Mental Wellness Crisis Response SOP Pipeline

A Python-based multi-agent demonstration pipeline for processing synthetic mental wellness scenarios through intake, preliminary warning-signal detection, safety review, and response drafting.

## Project Objective

This project demonstrates how a structured AI-assisted workflow can support a proposed mental wellness crisis response SOP.

It is a technical demonstration only. It is not a clinical tool, diagnostic system, emergency service, or approved organizational SOP.

## Features

- Sequential multi-agent workflow.
- Deterministic mock provider for offline execution.
- Optional Google Gemini provider.
- Pydantic input validation.
- Preliminary predefined warning-phrase detection.
- Mandatory human review for every scenario.
- Suggested responses requiring human approval.
- Pytest test suite.
- Documented safety limitations and authoritative sources.

## Agent Architecture

1. Intake Agent — validates and receives the scenario.
2. Risk Assessment Agent — checks for predefined warning phrases.
3. Safety Review Agent — identifies whether urgent human review is required.
4. Response Generation Agent — prepares a response draft for human review.

## Technology Stack

- Python 3.12
- Pydantic
- Google Gemini API
- python-dotenv
- Pytest

## Project Structure

    agents/
    providers/
    workflows/
    schemas/
    knowledge_base/
    tests/
    docs/
    ai_interaction_log/
    main.py
    config.py
    requirements.txt
    .env.example

## Installation

Clone the repository or open the project folder.

Create and activate a virtual environment:

    python -m venv venv
    .\venv\Scripts\Activate.ps1

Install dependencies:

    pip install -r requirements.txt

## Configuration

The default provider is the mock provider.

Example `.env` configuration:

    LLM_PROVIDER=mock
    GEMINI_API_KEY=
    GEMINI_MODEL=gemini-2.5-flash

For Gemini, add an authorized API key to your local `.env` file and change `LLM_PROVIDER=gemini`.

Never commit `.env` or API credentials.

## Run the Application

    python main.py

The demonstration runs three synthetic scenarios.

## Run Tests

    python -m pytest -q

The test suite currently contains 9 passing tests.

## Documentation

- `docs/design_decisions.md` — architecture and design choices.
- `docs/operator_manual.md` — instructions for running the application.
- `docs/developer_manual.md` — technical implementation details.
- `knowledge_base/escalation_policy.md` — proposed demonstration escalation policy.
- `knowledge_base/sop_chapters.md` — proposed SOP chapter structure.
- `knowledge_base/source_register.md` — authoritative source register.
- `ai_interaction_log/` — AI usage disclosure and available conversation records.
- `knowledge_base/risk_assessment_rubric.md` — risk assessment rubric.
- `docs/cli_and_workflow.md` — CLI commands, agent workflow, provider architecture, and safety controls.

## Safety and Limitations

- All demonstration inputs must be synthetic.
- Keyword matching is not clinically validated.
- The system may miss warning signs or flag phrases without context.
- An empty warning-signal list does not establish that someone is safe.
- Every scenario requires trained human review.
- No diagnosis or automated safety clearance is provided.
- No emergency contact or referral is initiated automatically.
- Generated responses must be reviewed before use.

## Future Improvements

- Clinically reviewed and validated assessment rubric.
- Stronger multilingual and contextual signal detection.
- Secure reviewer authentication and audit logging.
- Robust provider failure handling.
- Approved human escalation integrations.
- Additional integration and security tests.

## AI Assistance Disclosure

AI assistance was used for planning, implementation guidance, debugging, testing guidance, and documentation. See `ai_interaction_log/AI_USAGE_DISCLOSURE.md` and the transcript index for details.

## Disclaimer

This project is an educational engineering demonstration. It must not be used to make clinical decisions or replace qualified professionals, emergency services, or approved organizational procedures.
