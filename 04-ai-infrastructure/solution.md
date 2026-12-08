# Day 04 — Exercise Solutions

## Inference Server Answers

### Question: CPU vs GPU for inference?
**Answer**: Use CPU for:
- Small models (GPT-2, Llama-3-8B quantized)
- Low throughput (< 10 RPS)
- Cost-sensitive workloads
- Development/testing

Use GPU for:
- Large models (Llama-3-70B, GPT-4 class)
- High throughput (> 10 RPS)
- Low latency requirements
- Production serving

### Question: What is continuous batching?
**Answer**: Continuous batching (iteration-level batching) allows new requests to join a batch as soon as existing requests complete, rather than waiting for the entire batch to finish. This improves throughput and reduces tail latency.

### Question: When to use quantization?
**Answer**: Use quantization when:
- GPU memory is limited (fit larger model on same hardware)
- Cost is a concern (fewer GPUs needed)
- Slight accuracy loss is acceptable
- Latency must be reduced (smaller model = faster)

## Kubernetes Deployment Sample

```yaml
resources:
  requests:
    memory: "4Gi"
    cpu: "2000m"
    nvidia.com/gpu: 1
  limits:
    memory: "8Gi"
    cpu: "4000m"
    nvidia.com/gpu: 1
```

## Key Takeaways
- GPUs are expensive; right-size for your workload
- Continuous batching significantly improves throughput
- Quantization trades small accuracy for large cost savings
- Health checks and autoscaling are essential for production
