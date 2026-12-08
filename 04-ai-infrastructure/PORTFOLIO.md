# Day 04 — Portfolio Artifacts

## Required Artifacts

- [ ] Inference architecture diagram (GPU nodes, model servers, load balancer, autoscaler)
- [ ] Capacity plan (GPUs needed for expected QPS)
- [ ] Cost comparison (CPU vs GPU, on-demand vs spot, self-hosted vs managed)
- [ ] Working inference server with health checks and metrics

## Suggested Additional Artifacts

- [ ] ADR: "Self-hosted vLLM vs managed inference API"
- [ ] Benchmark results: tokens/second, latency, throughput by batch size
- [ ] Autoscaling policy: CPU/memory thresholds, min/max replicas
- [ ] Disaster recovery: Multi-region inference, model failover

## Review Checklist

- [ ] Deployment includes resource requests/limits
- [ ] Health checks configured (liveness + readiness)
- [ ] Autoscaling policy defined
- [ ] GPU node selector or tolerations included (if using GPU)
