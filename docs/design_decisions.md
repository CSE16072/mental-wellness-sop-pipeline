
# Design Decisions

## 1. Project Architecture

The project uses a modular, multi-agent pipeline.

The four agents are:
1. Intake Agent – validates and collects scenario information.
2. Risk Assessment Agent – identifies predefined warning phrases.
3. Safety Review Agent – flags cases requiring urgent human review.
4. Response Generation Agent – prepares a suggested response for review.

## 2. LLM Provider

Two providers are supported:
- Mock Provider: deterministic responses; works without API credentials.
- Gemini Provider: uses Google's Gemini API for model-generated responses.

The mock provider is the default so reviewers can run the project locally.

## 3. Risk Signal Detection

The current implementation uses predefined phrases to demonstrate warning-signal detection.

This is not a clinical risk assessment. It cannot reliably identify all crisis situations or determine that a person is safe.

## 4. Human Oversight

Every scenario requires human review.

The system does not:
- Diagnose mental health conditions.
- Automatically declare a person safe.
- Contact emergency services.
- Send messages without human approval.

## 5. Privacy

Only synthetic demonstration scenarios are used. No real student or patient information should be entered.

## 6. Limitations

- Keyword matching may miss warning signals.
- Context, language, and individual circumstances are not fully understood.
- The response templates are demonstrations, not approved clinical SOPs.
- Operational deployment requires validated procedures, trained reviewers, and appropriate organizational approval.
