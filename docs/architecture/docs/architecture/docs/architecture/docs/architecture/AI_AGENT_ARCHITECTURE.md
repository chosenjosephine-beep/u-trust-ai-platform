
# U-TRUST AI — Central Agent Architecture

## 1. Purpose

This document defines the central AI agent architecture of U-TRUST.

U-TRUST will operate a hybrid AI agent ecosystem controlled by a central orchestration system.

The platform will own its agent workflows, permissions, business rules, intelligence data and evaluation processes.

Third-party AI models may be integrated as replaceable components.

## 2. Architecture Model

Architecture: Central orchestrator with specialised agents.

Operating model: Hybrid AI agents.

Decision authority: U-TRUST-controlled.

Execution model: Permission-based and human-supervised where required.

## 3. Central AI Orchestrator

The orchestrator is responsible for:

- Receiving intelligence requests.
- Identifying the required task.
- Checking user permissions.
- Selecting appropriate agents.
- Providing authorised information to agents.
- Coordinating agent execution.
- Cross-checking findings.
- Applying confidence and risk rules.
- Requesting human approval.
- Recording decisions and audit information.
- Returning structured results.

Agents must not bypass the orchestrator's security controls.

## 4. Specialised AI Agents

### 4.1 Identity Agent

Responsibilities:
- Analyse submitted device identifiers.
- Compare device information with trusted specifications.
- Identify inconsistencies.
- Record identity assessment evidence.

Restrictions:
- Cannot invent identifiers.
- Cannot independently certify authenticity.
- Must disclose unavailable verification sources.

### 4.2 Fraud Intelligence Agent

Responsibilities:
- Detect suspicious patterns.
- Identify conflicting device records.
- Analyse unusual assessment histories.
- Recommend further investigation.

Restrictions:
- Missing information is not proof of fraud.
- Risk indicators must be explainable.
- High-impact findings require review.

### 4.3 Diagnostics Agent

Responsibilities:
- Interpret supported diagnostic tests.
- Compare results against suitable reference values.
- Identify abnormal readings.
- Produce condition assessments.

Restrictions:
- Cannot claim to have performed a test that was not conducted.
- Must identify device and operating-system limitations.

### 4.4 Predictive Intelligence Agent

Responsibilities:
- Analyse historical device assessments.
- Identify condition trends.
- Estimate deterioration risks where sufficient data exists.
- Recommend further inspection.

Restrictions:
- Predictions must communicate uncertainty.
- Insufficient historical data must be disclosed.
- Predictions are not guaranteed failure diagnoses.

### 4.5 Evidence Intelligence Agent

Responsibilities:
- Evaluate evidence sources.
- Check completeness and consistency.
- Identify conflicting information.
- Classify evidence reliability.

Evidence categories:
- Independently verified
- Cross-validated
- Device-reported
- Documented
- Inferred
- Unknown
- Conflicting

### 4.6 Recommendation Agent

Responsibilities:
- Recommend appropriate next steps.
- Suggest repair or inspection workflows.
- Explain assessment outcomes.
- Present options based on available evidence.

Restrictions:
- Cannot override verification evidence.
- Must distinguish recommendations from confirmed findings.

### 4.7 Business Intelligence Agent

Responsibilities:
- Analyse authorised business records.
- Support inventory intelligence.
- Analyse repair and assessment trends.
- Produce operational reports.

Restrictions:
- Must respect organisation-level data separation.
- Cannot expose another organisation's confidential information.

### 4.8 Customer Assistance Agent

Responsibilities:
- Explain platform functions.
- Answer device-related questions using authorised information.
- Guide users through assessments.
- Explain reports in accessible language.

Restrictions:
- Cannot fabricate device results.
- Cannot access unauthorised records.
- Cannot approve sensitive decisions.

## 5. Agent Communication

All agent requests must pass through the central orchestrator.

Each agent request must include:

- Request ID
- Agent ID
- Task description
- Authorised input references
- User or organisation context
- Permission scope
- Expected output format

Each agent response must include:

- Request ID
- Agent ID
- Findings
- Evidence references
- Uncertainty information
- Warnings
- Model or rules version
- Completion status

## 6. Agent Permissions

Agents operate with least-privilege permissions.

Agents may analyse authorised data and produce findings.

Only authorised backend services may modify protected records.

Sensitive operations require human approval.

An agent cannot approve its own high-impact decision.

## 7. Decision Governance

Decision levels:

Level 1: Informational assistance.

Level 2: Approved routine workflow execution.

Level 3: Human-approved consequential actions.

The platform must record approval identity, timestamp and decision context.

## 8. AI Memory and Knowledge

U-TRUST will distinguish:

- User conversation context
- Device history
- Organisation records
- Validated knowledge
- Model parameters
- Agent execution history

Conversation content must not automatically become verified device knowledge.

Access to memory must follow privacy and permission rules.

## 9. Model Provider Independence

The orchestration layer must not depend on a single AI provider.

External AI models must be replaceable through defined interfaces.

Core verification rules must remain operational independently of generative AI.

## 10. Learning and Improvement

The platform will collect eligible and validated feedback.

Model updates must pass evaluation before deployment.

Production models must be versioned.

Performance monitoring and rollback procedures are mandatory.

## 11. Security

- Agent authentication.
- Permission enforcement.
- Protected service communication.
- Input validation.
- Audit logging.
- Data minimisation.
- Secure handling of uploaded evidence.
- Protection against prompt injection and malicious instructions.

## 12. Initial Implementation Strategy

The first implementation will use:

- Python.
- FastAPI.
- PostgreSQL.
- A U-TRUST-owned orchestration service.
- Deterministic verification rules.
- Replaceable AI model adapters.
- Structured agent inputs and outputs.

Initially, agents may share an AI model while retaining separate responsibilities and permissions.

## 13. Acceptance Criteria

UT-AI-001: All agents are coordinated through the orchestrator.

UT-AI-002: Every agent has defined permissions.

UT-AI-003: Important findings reference supporting evidence.

UT-AI-004: Agents disclose unknown or unavailable information.

UT-AI-005: High-impact decisions require human approval.

UT-AI-006: Agent requests and decisions are auditable.

UT-AI-007: External AI models are replaceable.

UT-AI-008: Production model changes require evaluation.

UT-AI-009: Basic verification works without generative AI.

UT-AI-010: Agent access respects user and organisation permissions.
