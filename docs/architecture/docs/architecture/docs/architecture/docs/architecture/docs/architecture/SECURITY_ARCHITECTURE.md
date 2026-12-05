
# U-TRUST AI — Security and Access-Control Architecture

## 1. Purpose

This document defines the security, privacy, identity and access-control architecture of U-TRUST AI.

Security must be integrated into every platform layer.

## 2. Security Principles

- Zero Trust Security.
- Least-privilege access.
- Privacy by design.
- Data minimisation.
- Secure development.
- Defence in depth.
- Continuous security monitoring.
- Auditable decisions and operations.

## 3. User Roles

The initial platform roles are:

1. Consumer
2. Retailer
3. Technician
4. Repair Centre
5. Refurbisher
6. Institution
7. Manufacturer
8. Platform Administrator
9. Security Administrator

Users may have more than one role where authorised.

## 4. Authentication

The platform must support:

- Secure account registration.
- Secure login.
- Password protection.
- Password recovery.
- Session management.
- Optional multi-factor authentication.
- Account suspension and recovery.

Authentication must use established security libraries and standards.

Passwords must never be stored as plain text.

## 5. Role-Based Access Control

Access permissions must be assigned according to user roles.

Consumers may access their authorised records.

Retailers may access their own organisation's authorised records.

Technicians may access assigned work.

Institutions may access their authorised organisational information.

Administrators may perform approved administrative tasks.

## 6. Organisation Data Isolation

Each organisation must have logically separated records.

A user must not access another organisation's private records without explicit authorisation.

Database-level policies must enforce appropriate access restrictions.

## 7. AI Agent Security

Every AI agent must have:

- Unique agent identity.
- Defined permission scope.
- Restricted data access.
- Approved tool access.
- Auditable execution history.

AI agents must not bypass backend security.

Agents must not independently grant themselves permissions.

## 8. Human Approval

Human approval is required for designated sensitive operations.

Examples:

- High-impact fraud classifications.
- Device certification.
- Consequential ownership changes.
- Sensitive account actions.
- Protected administrative operations.

An AI agent cannot approve its own restricted action.

## 9. Data Protection

- Encrypt data in transit.
- Encrypt sensitive data at rest.
- Protect authentication credentials.
- Restrict access to personal information.
- Apply data retention policies.
- Support appropriate data correction and deletion requests.
- Protect personal information during ownership transfers.

## 10. Evidence Security

Uploaded photographs and documents must:

- Be associated with authorised records.
- Have controlled access.
- Have traceable upload information.
- Be protected against unauthorised modification.
- Retain their evidence provenance.

## 11. Audit Logging

Record important activities:

- User authentication.
- Access to protected records.
- Device record changes.
- Assessment changes.
- Evidence uploads.
- AI agent decisions.
- Human approvals.
- Administrative actions.

Audit records must be protected against unauthorised modification.

## 12. API Security

- Enforce authentication.
- Validate input.
- Apply rate limits.
- Protect against unauthorised requests.
- Use secure error handling.
- Apply endpoint-level permissions.
- Protect secrets and credentials.

## 13. AI Security

Protect the system against:

- Prompt injection.
- Malicious uploaded content.
- Unauthorised agent tool use.
- Sensitive data disclosure.
- Model output manipulation.
- Unsafe automated actions.

AI outputs must be checked before consequential actions.

## 14. Compliance

The system must be designed for applicable data protection and privacy obligations in Uganda.

Relevant legislation includes the Data Protection and Privacy Act 2019.

Regional expansion must include country-specific legal assessments.

## 15. Security Testing

Before production:

- Authentication testing.
- Access-control testing.
- Organisation isolation testing.
- API security testing.
- Database security testing.
- File upload testing.
- AI agent permission testing.
- Backup and recovery testing.

## 16. Security Acceptance Criteria

UT-SEC-001: Protected endpoints require authentication.

UT-SEC-002: Users cannot access unauthorised organisation records.

UT-SEC-003: AI agents cannot bypass permissions.

UT-SEC-004: Sensitive actions require authorised approval.

UT-SEC-005: Passwords are securely hashed.

UT-SEC-006: Important operations are auditable.

UT-SEC-007: Uploaded evidence has controlled access.

UT-SEC-008: Secrets are not committed to source control.

UT-SEC-009: Data retention and deletion procedures are defined.

UT-SEC-010: Security tests pass before production release.
