# Research status and scope

As of 2026-12-30, the broader local Hybrid CLS effort has explored gradient probes, bounded episodic state, adapter updates, CPU/GPU numerical comparisons and early serving integration. Those experiments remain **separate from this public repository** until source provenance and reproducibility have been reviewed.

## Claims this repository does not make

- That the enclosed educational example is the production or experimental C++ Hybrid CLS implementation.
- That an LLM has acquired durable knowledge from the example.
- That an observed decrease in training loss establishes holdout generalization.
- That CPU/GPU numerical parity holds for all shapes, thread counts or devices.
- That multi-client serving isolation and restart persistence have passed end-to-end testing.

## Reproducing the public example

Use Python 3.10+ and no third-party packages:

```bash
python -m unittest discover -s tests -v
python -m examples.episodic_memory
```

The example intentionally models only two ideas: a capacity-limited list of recent episodes and an explicit, count-based consolidation step. It is not a neural implementation. All examples and tests were newly prepared for this public educational package.

## Next milestones

1. Verify authorship, upstream licenses, derivative-work status and notices for the experimental C++ modules.
2. Review exact source snapshots rather than publishing uncommitted changes.
3. Export small public datasets and test fixtures with documented provenance.
4. Publish numerical and holdout quality reports including failures and blocked gates.
5. Add build and runtime integration instructions once independently reproducible.
