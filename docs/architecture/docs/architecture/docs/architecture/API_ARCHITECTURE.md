
# U-TRUST AI — API Architecture

## 1. Purpose

The U-TRUST API connects all platform interfaces, backend services, database systems and AI agents.

It provides secure and structured communication between platform components.

## 2. Technology

Primary backend framework: Python FastAPI.

API style: REST API.

Data format: JSON.

API documentation: OpenAPI.

Database: PostgreSQL.

## 3. API Architecture

The API will contain the following service groups:

### Authentication API
- User registration
- User login
- Session management
- Access permissions

### User API
- User profiles
- Account settings
- User roles

### Organisation API
- Business registration
- Organisation profiles
- Organisation membership
- Organisation permissions

### Device API
- Register device
- Retrieve device details
- Update device records
- Search devices

### Verification API
- Submit verification request
- Compare device information
- Retrieve verification findings
- Generate verification reports

### Diagnostics API
- Create assessment
- Submit test results
- Retrieve diagnostic history
- Generate condition reports

### Evidence API
- Upload evidence
- Retrieve authorised evidence
- Record evidence source
- Track verification status

### Device Passport API
- Retrieve lifecycle history
- Record repair events
- Record component changes
- Manage ownership transfers

### AI Agent API
- Submit intelligence requests
- Route requests to specialised agents
- Retrieve agent findings
- Record model versions
- Request human review

### Administration API
- Manage platform configuration
- Manage permissions
- Monitor system activity
- Review audit records

## 4. API Security

- Authentication required for protected endpoints.
- Role-based access control.
- Organisation-level access restrictions.
- Input validation.
- Rate limiting.
- Secure error handling.
- Audit logging.
- Protection against unauthorised data access.

## 5. AI API Rules

- AI agents must not bypass backend permissions.
- Important outputs must reference supporting evidence.
- Unknown information must remain unknown.
- Sensitive actions require authorised approval.
- Every consequential AI decision must be auditable.

## 6. API Versioning

Initial API version: v1.

Example prefix:

/api/v1/

Future versions must preserve backward compatibility where practical.

## 7. Initial Endpoint Plan

POST /api/v1/users/register

POST /api/v1/devices

GET /api/v1/devices/{device_id}

POST /api/v1/assessments

GET /api/v1/assessments/{assessment_id}

POST /api/v1/evidence

POST /api/v1/ai/analyse

GET /api/v1/passports/{device_id}

## 8. Development Principles

- Modular services.
- Clear separation of responsibilities.
- Secure-by-design development.
- Documented API contracts.
- Automated testing.
- Replaceable AI providers.
- U-TRUST ownership of source code.
