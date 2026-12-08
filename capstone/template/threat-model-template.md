# Capstone — Threat Model

## Threats

| ID | Threat | Asset Affected | Severity | Likelihood | Mitigation | Owner |
|----|--------|----------------|----------|------------|------------|-------|
| T-01 | [Threat description] | [Asset] | [Critical/High/Med/Low] | [High/Med/Low] | [Mitigation] | [Team] |
| T-02 | [Threat description] | [Asset] | [Critical/High/Med/Low] | [High/Med/Low] | [Mitigation] | [Team] |

## STRIDE Analysis

| Category | Threat | Mitigation |
|----------|--------|------------|
| Spoofing | [Description] | [Control] |
| Tampering | [Description] | [Control] |
| Repudiation | [Description] | [Control] |
| Information Disclosure | [Description] | [Control] |
| Denial of Service | [Description] | [Control] |
| Elevation of Privilege | [Description] | [Control] |

## Data Flow Security

| Data Flow | Classification | Encryption | Access Control | Logging |
|-----------|---------------|------------|----------------|---------|
| [Flow] | [Public/Internal/Confidential/Restricted] | [TLS/None] | [RBAC/ABAC] | [Yes/No] |

## Security Controls

| Control | Implementation | Verification |
|---------|---------------|--------------|
| Authentication | [SSO/OIDC/JWT] | [Test/Review] |
| Authorization | [RBAC/OPA] | [Test/Review] |
| Encryption at Rest | [AES-256] | [Audit] |
| Encryption in Transit | [TLS 1.2+] | [Audit] |
| Input Validation | [Schema/Pydantic] | [Test] |
| Output Filtering | [PII redaction] | [Test] |
| Audit Logging | [Immutable log] | [Review] |

## Residual Risks

| Risk | Residual Severity | Accepted By | Date |
|------|-------------------|-------------|------|
| [Risk] | [High/Med/Low] | [Name] | [Date] |
