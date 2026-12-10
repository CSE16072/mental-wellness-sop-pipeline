
# Mental Wellness Crisis Response – Proposed Escalation Policy

**Version:** 1.0  
**Date:** 10 December 2026  
**Status:** Demonstration policy – requires organizational and qualified clinical approval.

## 1. Purpose

Define how the software handles synthetic mental wellness scenarios while keeping trained human reviewers responsible for decisions.

This document is a proposed software workflow, not an officially approved clinical SOP.

## 2. Workflow

### Stage 1 – Intake
- Accept a validated synthetic scenario.
- Record its scenario ID and input.
- Do not request unnecessary personal information.
- Pass the case to the next stage.

### Stage 2 – Warning Signal Detection
- Check for predefined demonstration warning phrases.
- Record any matching phrases.
- Treat a match as a reason for urgent human review.
- Do not interpret the absence of a match as evidence of safety.

### Stage 3 – Human Safety Review
- Require a trained reviewer for every case.
- Prioritize cases with possible urgent warning signals.
- The reviewer must follow the organization's approved crisis-response procedure.
- Refer clinical decisions to appropriately qualified professionals.

### Stage 4 – Response Preparation
- Generate a draft response for review.
- Do not send it automatically.
- Require human approval before any communication.
- Do not claim that the person is safe based on automated output.

## 3. Escalation Categories

| Category | Software behavior | Human action |
|---|---|---|
| Possible urgent warning signal | Flag for urgent review | Follow approved urgent-response procedure |
| No predefined signal detected | Keep case open for review | Review normally; do not assume safety |
| Ambiguous or incomplete input | Flag for clarification | Reviewer determines next step |
| Technical or provider failure | Mark processing failure | Route to designated human fallback |

These are workflow categories, not clinical risk levels.

## 4. Referral Information

For India, the official Tele-MANAS service provides mental health support through:

- Helpline: 14416
- Alternate toll-free number: 1800-89-14416
- Service: 24x7 tele-mental health support.

Official information:
https://www.dghs.mohfw.gov.in/national-mental-health-programme.php

For immediate danger, follow the organization's approved emergency procedure and seek urgent assistance, including the nearest hospital where appropriate.

## 5. Privacy and Confidentiality

- Use synthetic data in demonstrations.
- Do not store real patient or student messages in test fixtures.
- Restrict access to sensitive information.
- Review applicable confidentiality and data-protection requirements before deployment.

Reference: Mental Healthcare Act, 2017, Section 23.

## 6. Mandatory Safety Controls

1. Human review is mandatory for every scenario.
2. Automated clearance is always false.
3. No clinical diagnosis is generated.
4. No emergency service is contacted automatically.
5. No response is sent without human approval.
6. A missing warning signal must never be interpreted as a safe outcome.
7. Provider failures must not bypass human oversight.

## 7. Limitations

This policy does not replace:
- Clinical assessment.
- A qualified mental health professional.
- An organization's approved crisis-response SOP.
- Legal review.
- Emergency services.

The organization must validate and approve its real-world procedures before deployment.
