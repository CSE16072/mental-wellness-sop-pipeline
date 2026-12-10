
# Operator Manual
## Mental Wellness Crisis Response SOP Pipeline

### 1. Overview

This application demonstrates a multi-agent workflow for processing synthetic mental wellness scenarios.

It uses four agents:
1. Intake Agent
2. Risk Assessment Agent
3. Safety Review Agent
4. Response Generation Agent

### 2. Requirements

- Python 3.12+
- Virtual environment
- Dependencies from requirements.txt

### 3. Installation

Open PowerShell in the project directory.

Create a virtual environment:

    python -m venv venv

Activate it:

    .\venv\Scripts\Activate.ps1

Install dependencies:

    pip install -r requirements.txt

### 4. Run the Application

Use the default mock provider:

    python main.py

The mock provider does not require an API key.

### 5. Run Tests

    python -m pytest -q

All tests should pass before demonstrating the application.

### 6. Understanding the Output

Each scenario produces:
- Scenario ID
- Pipeline status
- Intake result
- Warning signals
- Human-review requirement
- Safety-review result
- Suggested response

### 7. Important Safety Instructions

- Use synthetic scenarios only.
- Do not enter real student or patient information.
- Treat warning signals as preliminary software flags only.
- Every scenario requires human review.
- Never treat an empty warning-signal list as proof of safety.
- Do not send generated responses automatically.
- Follow the organization's approved emergency procedures.

### 8. Gemini Provider

The application also supports Gemini.

To enable it:
1. Obtain an authorized Gemini API key.
2. Add it to the local .env file.
3. Set LLM_PROVIDER=gemini.
4. Set GEMINI_MODEL to a supported model.
5. Run python main.py.

Never commit the API key to GitHub.

### 9. Troubleshooting

**Missing API key**
- Check GEMINI_API_KEY in .env.
- Confirm LLM_PROVIDER is set correctly.

**ModuleNotFoundError**
- Activate the virtual environment.
- Run pip install -r requirements.txt.

**Test failures**
- Run python -m pytest -v.
- Read the failing test and traceback.

**Provider error**
- Check network access and provider configuration.
- Use the mock provider for offline demonstrations.

### 10. Deployment Restrictions

This is a demonstration project, not a production clinical system.

Production use requires qualified clinical review, organizational approval, privacy controls, validated procedures and appropriate testing.
