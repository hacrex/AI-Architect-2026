# Security Policy

## Supported Versions

| Version | Supported          |
|---------|--------------------|
| main    | :white_check_mark: |
| < 1.0   | :x:                |

## Reporting a Vulnerability

We take security seriously. If you discover a security vulnerability, please report it responsibly.

### How to Report

1. **Do not** open a public GitHub issue for security vulnerabilities.
2. Email the maintainer at [security@example.com](mailto:security@example.com) with:
   - Description of the vulnerability
   - Steps to reproduce
   - Affected components / files
   - Suggested fix (if any)
3. We will acknowledge receipt within 48 hours.
4. We will provide a remediation plan within 7 days.
5. We will credit you in the release notes (unless you prefer anonymity).

### Scope

- All code under `*/sample-app/` (Python FastAPI apps)
- All code under `common/` (shared components)
- All code under `Site/` (documentation website)
- Configuration files under `*/config/`

### Out of Scope

- Third-party dependencies (report directly to their maintainers)
- Social engineering / phishing
- Physical access attacks
- Denial of service without code execution

### Preferred Languages

English

### Disclosure Policy

We follow a 90-day disclosure timeline. If no fix is available within 90 days, we will notify you before making any public disclosure.

## Security Best Practices in This Repo

- **No secrets committed**: `.env` files are gitignored; `.env.example` templates are provided
- **CORS restricted**: `allow_origins` is set from environment, never wildcard `*` with credentials
- **Generic error messages**: Internal exceptions are logged server-side; clients receive generic messages
- **Input validation**: All API endpoints use Pydantic models for request validation
- **Dependency scanning**: CI runs `bandit` and `pip-audit` on pull requests
