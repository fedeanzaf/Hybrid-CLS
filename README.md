# Hybrid CLS

**Experimental research on complementary learning systems for language-model inference.**

Hybrid CLS explores how complementary memory mechanisms—fast episodic acquisition, selective consolidation, and slower adaptive learning—can be integrated with neural inference. The project investigates bounded test-time updates, episodic state, adapter-based learning, and isolation between independent inference sessions.

## Project status

**Active research / alpha.** Hybrid CLS is not a production-ready library or a validated general continual-learning system. Experimental results should not be interpreted as proof of long-term retention, generalization, or improved downstream task performance.

Current engineering work studies:

- Episodic memory and bounded state updates during inference.
- Adapter-based optimization and numerical gradient verification.
- Per-session state isolation and explicit opt-in behavior.
- Reproducible CPU/GPU checks, parity, regression and quality gates.
- Explicit negative results and unresolved numerical discrepancies.

## Implementation and reproducibility

This repository currently provides a **standalone, standard-library Python educational example and tests** illustrating bounded episodic memory and explicit consolidation; see [reproducibility and limitations](docs/RESEARCH_STATUS.md). **This is not the neural Hybrid CLS implementation.** The original experimental C++ implementation and test artifacts have **not** been imported yet, pending provenance review, dependency/license assessment and removal of local configuration and sensitive data.

The implementation is currently explored against a separately maintained PolyStrata-based experimental runtime. **This repository is not an official PolyStrata release, fork, or endorsement.** No model weights, GGUF files, private project documents, credentials, or proprietary evaluation data are included.

## Research questions

1. Can short-lived episodic memory and slower parameter adaptation coexist while preserving a strictly unchanged inference baseline when learning is disabled?
2. How can gradients, memory capacity, persistence and recovery be checked independently and deterministically?
3. What controlled evaluations can distinguish calibration on observed examples from generalization to unseen examples?
4. What isolation boundaries are necessary for multi-session or batched inference?

## Run the public example

Python 3.10+; no third-party packages required:

```bash
python -m unittest discover -s tests -v
python -m examples.episodic_memory
```

The example does not train a neural network and does not substantiate experimental performance claims.

## Planned public artifacts

- Independently distributable implementation modules and integration guidance.
- Small, self-contained test fixtures and numerical validation scripts.
- Reproduction instructions, benchmark protocols and explicitly labeled results.
- A limitations register documenting failed, blocked and incomplete gates.

## Contributions and licensing

The educational code and documentation **published in this repository** are available under the [MIT License](LICENSE). The separate experimental runtime incorporates work from PolyStrata and other upstream components; their respective copyright notices and licenses must be honored. No license is granted here for experimental source code **not published in this repository**.

Contributions and technical discussion are welcome after the initial code and licensing review. Please avoid reporting unverified results as demonstrated capabilities.

## Contact

GitHub: [@fedeanzaf](https://github.com/fedeanzaf)
