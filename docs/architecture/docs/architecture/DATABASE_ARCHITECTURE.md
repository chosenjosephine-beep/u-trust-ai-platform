
# U-TRUST AI — Database Architecture

## 1. Purpose

The database is the central source of structured device intelligence for U-TRUST AI.

It will support all six product divisions and the central AI agent ecosystem.

## 2. Database Technology

Primary database: PostgreSQL.

Initial development: Local development database.

Future production: Managed or self-hosted PostgreSQL.

Database ownership: U-TRUST.

## 3. Core Database Entities

### Users
Stores registered user accounts and profile references.

### Organisations
Stores registered businesses and institutions.

### Organisation Memberships
Connects users to organisations and defines their roles.

### Devices
Stores registered smartphone information.

Fields include:
- Device ID
- Brand
- Model
- Model number
- Serial or other identifiers where lawfully available
- Registration date
- Device status

### Assessments
Stores inspections and diagnostic results.

Fields include:
- Assessment ID
- Device ID
- Assessment type
- Assessment date
- Technician or assessor
- Overall result
- Assessment status

### Components
Stores known device component information.

Examples:
- Battery
- Display
- Camera
- Charging port
- Other supported components

### Events
Stores device lifecycle events.

Examples:
- Purchase documentation
- Repair
- Component replacement
- Servicing
- Ownership transfer
- Warranty event

### Evidence
Stores references to supporting records.

Examples:
- Inspection photographs
- Documents
- Diagnostic readings
- Device-reported information
- External verification results

Each evidence record must identify its source and verification status.

### Agent Decisions
Stores important AI-generated findings.

Fields include:
- Decision ID
- Agent name
- Related device or assessment
- Model version
- Evidence references
- Output classification
- Confidence information where calibrated
- Human review status
- Creation date

## 4. Data Relationships

- One user can have multiple assessments.
- One organisation can have multiple users.
- One device can have multiple assessments.
- One device can have multiple components.
- One device can have multiple lifecycle events.
- One assessment can have multiple evidence records.
- One AI decision can reference multiple evidence records.

## 5. Evidence Classification

Every important finding must distinguish:

1. Independently verified
2. Cross-validated
3. Device-reported
4. Documented
5. Inferred
6. Unknown
7. Conflicting

These classifications describe evidence quality and are not a guarantee of authenticity.

## 6. Security Requirements

- Role-based access control.
- Organisation-level data separation.
- Encryption in transit and at rest.
- Secure authentication.
- Audit logging.
- Data minimisation.
- Consent management.
- Protected ownership transfers.
- Defined retention and deletion rules.

## 7. AI Data Governance

AI-generated findings must not automatically become verified facts.

Training datasets must use eligible, validated and appropriately protected information.

Model versions and evaluation results must be recorded.

Human approval is required for designated high-impact decisions.

## 8. Future Expansion

The database must support:
- Multiple smartphone manufacturers.
- Multiple device models.
- Multiple countries and currencies.
- Regional verification integrations.
- Additional product divisions.
- Future AI agents.
