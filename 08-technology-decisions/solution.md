# Day 08 — Exercise Solutions

## Build vs Buy Answers

### Question: What factors favor building?
**Answer**: Build when:
- The capability is core competitive advantage
- No suitable vendor exists
- You need deep customization
- You have the team to build and maintain
- Long-term cost of buying exceeds building

### Question: What factors favor buying?
**Answer**: Buy when:
- The capability is commodity (not differentiating)
- Mature vendors exist with good SLAs
- You need to ship quickly
- You don't want to maintain undifferentiated infrastructure
- Vendor cost < total cost of building (including maintenance)

### Question: What are hidden costs of building?
**Answer**: Engineering salaries, infrastructure, maintenance, updates, security patches, documentation, training, opportunity cost (not building differentiators).

## Decision Matrix Sample

| Criteria | Weight | Managed API | Self-Hosted | Hybrid |
|----------|--------|-------------|-------------|--------|
| Cost | 30% | 2 | 4 | 4 |
| Control | 20% | 2 | 5 | 4 |
| Time to Market | 25% | 5 | 2 | 4 |
| Maintenance | 15% | 5 | 2 | 4 |
| **Weighted Score** | **100%** | **3.05** | **3.25** | **4.00** |

## Key Takeaways
- Build vs buy is not binary — hybrid options exist
- Hidden costs often make building more expensive than expected
- ADRs document decisions so they can be revisited
- Weighted scoring removes emotion from decisions
