# Trust scores in demos (narrative, not product spec)

This quickstart focuses on developer visibility and local evaluation signals.  
Production deployments may incorporate additional context, policies, and runtime signals.

In **dry-run** mode, the Python package applies **local demo scoring** so examples stay deterministic and offline-friendly. That produces a numeric signal and flags you can show in recordings—it is **not** a promise of how your org’s production trust model behaves.

**How to talk about it publicly**

- Position it as **visibility** and **guardrails**, not “our secret algorithm in a box.”
- Say **deployed Recon** applies your policies and evaluation; the quickstart only illustrates the integration shape.
- Avoid claiming parity between demo numbers and production scores.

**Implementation detail** lives in the open-source adapter (see **[reconai-langchain](https://github.com/Trustbyrecon/reconai-langchain)** and `TrustScorer` in source). Reason codes and thresholds may change; treat them as implementation, not a public contract.
