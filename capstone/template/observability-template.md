# Capstone — Observability Plan

## Metrics

### Infrastructure Metrics
| Metric | Target | Alert Threshold |
|--------|--------|-----------------|
| CPU Utilization | < 70% | > 80% |
| Memory Utilization | < 80% | > 90% |
| GPU Utilization | [target] | [threshold] |
| Disk I/O | [target] | [threshold] |

### Application Metrics
| Metric | Target | Alert Threshold |
|--------|--------|-----------------|
| Request Rate | [rps] | [threshold] |
| Error Rate | < 1% | > 5% |
| P95 Latency | < 2s | > 5s |
| Throughput | [rps] | [threshold] |

### AI Metrics
| Metric | Target | Alert Threshold |
|--------|--------|-----------------|
| Token Usage per Request | [tokens] | [threshold] |
| Cost per Request | $X | $Y |
| Hallucination Rate | < 5% | > 10% |
| Groundedness Score | > 95% | < 90% |

## Logs

| Log Type | Retention | Storage |
|----------|-----------|---------|
| Application Logs | 30 days | [S3/ELK] |
| Access Logs | 90 days | [S3/ELK] |
| Audit Logs | 1 year | [S3/ELK] |
| Security Logs | 1 year | [S3/ELK] |

## Traces

| Trace Type | Sample Rate | Backend |
|------------|-------------|---------|
| Request Traces | 10% | [Jaeger/Tempo] |
| LLM Traces | 100% | [Langfuse/Phoenix] |
| Agent Traces | 100% | [Langfuse/Phoenix] |

## SLOs

| SLO | Target | Measurement Window |
|-----|--------|-------------------|
| Availability | 99.9% | 30 days |
| Latency (P95) | < 2s | 30 days |
| Error Rate | < 1% | 30 days |

## Alerts

| Alert Name | Condition | Severity | Notification |
|------------|-----------|----------|--------------|
| High Error Rate | error_rate > 5% for 5min | Critical | PagerDuty |
| High Latency | p95_latency > 5s for 10min | Warning | Slack |
| Cost Spike | daily_cost > $500 | Critical | Email |
| Drift Detected | similarity < 0.85 | Warning | Slack |

## Dashboards

| Dashboard | Audience | Panels |
|-----------|----------|--------|
| Executive | Leadership | Cost, usage, SLO compliance |
| Operations | SRE | Latency, errors, infrastructure |
| AI/ML | ML Engineers | Token usage, model performance, drift |
| Security | Security Team | Auth failures, PII detections, threats |
