\# CLI and Workflow Design



\## 1. Command-Line Interface (CLI)



The project provides a simple command-line interface for running the Mental Wellness Crisis Response SOP Pipeline.



\### Main command



```bash

python main.py

```



The command starts the demonstration pipeline and processes three predefined synthetic scenarios.



\### Available commands



| Command | Purpose |

|---|---|

| `python main.py` | Runs the demonstration scenarios |

| `python -m pytest -q` | Runs the automated test suite |

| `pip install -r requirements.txt` | Installs project dependencies |



\### Provider configuration



The application uses the deterministic mock provider by default.



The provider can be configured through the `.env` file:



```env

LLM\_PROVIDER=mock

GEMINI\_API\_KEY=

GEMINI\_MODEL=gemini-2.5-flash

```



To use Gemini, configure a valid API key and set `LLM\_PROVIDER=gemini`.



\### Input and output



The demonstration uses predefined synthetic scenario messages.



Each scenario includes:

\- Scenario identifier.

\- Message text.

\- Synthetic data source.

\- Consent-to-contact indicator.

\- Location-known indicator.



The pipeline produces structured output containing:

\- Scenario identifier.

\- Pipeline execution status.

\- Intake result.

\- Preliminary warning signals.

\- Safety review result.

\- Suggested response.

\- Human-review requirement.



\## 2. Multi-Agent Workflow



The pipeline follows a sequential workflow with four agents.



\### Workflow stages



\*\*Stage 1 — Intake Agent\*\*



\- Receives the scenario.

\- Validates the input.

\- Passes the scenario to the next stage.



\*\*Stage 2 — Risk Assessment Agent\*\*



\- Checks the message for predefined warning phrases.

\- Records detected warning signals.

\- Flags scenarios that require urgent human review.

\- Does not provide a clinical diagnosis or validated risk score.



\*\*Stage 3 — Safety Review Agent\*\*



\- Reviews the preliminary assessment.

\- Determines whether urgent human review is required.

\- Keeps human review mandatory for every scenario.

\- Does not automatically clear any case.



\*\*Stage 4 — Response Generation Agent\*\*



\- Prepares a suggested response.

\- Uses the selected LLM provider or deterministic mock provider.

\- Marks the response for human review.

\- Does not send messages automatically.



\## 3. Workflow Sequence



```text

Synthetic Scenario

&#x20;      |

&#x20;      v

&#x20; Intake Agent

&#x20;      |

&#x20;      v

Risk Assessment Agent

&#x20;      |

&#x20;      v

&#x20;Safety Review Agent

&#x20;      |

&#x20;      v

Response Generation Agent

&#x20;      |

&#x20;      v

Structured Pipeline Output

&#x20;      |

&#x20;      v

Mandatory Human Review

```



\## 4. Provider Architecture



The application supports two provider implementations:



\*\*Mock Provider\*\*

\- Deterministic output.

\- No API key required.

\- Suitable for offline demonstrations and automated tests.



\*\*Gemini Provider\*\*

\- Connects to Google's Gemini API.

\- Requires a valid API key.

\- Generates model-based responses.



Both providers implement the common provider interface, allowing the agents to use either provider through the same workflow.



\## 5. Error Handling and Safety Controls



\- Input validation is handled using Pydantic.

\- Unsupported provider configuration is rejected.

\- Provider errors must not be interpreted as successful safety assessments.

\- Human review remains mandatory.

\- No diagnosis, automatic safety clearance, or autonomous emergency contact is performed.



\## 6. Design Limitations



The current CLI is a demonstration interface rather than a production case-management application.



It uses predefined synthetic scenarios and does not provide a persistent database, reviewer dashboard, or authenticated user management.



The warning-phrase detection is illustrative and not clinically validated.



\## 7. Future Enhancements



\- Interactive CLI for entering synthetic scenarios.

\- Structured JSON output export.

\- Reviewer authentication and audit trail.

\- Improved provider error handling.

\- Integration with approved human-review systems.



These enhancements would require appropriate security, privacy, clinical governance, and organizational approval before real-world deployment.

