# GhostLog (demo execution timeline)

**GhostLog** is an append-only, in-memory timeline of run- and step-level events. It is **dry-run friendly** (no backend required) and useful for **teaching** and **terminal demos**.

It is **not** the full Recon.AI audit or fleet observability product—those surfaces depend on your deployment and entitlements.

This quickstart focuses on developer visibility and local evaluation signals.  
Production deployments may incorporate additional context, policies, and runtime signals.

Enable on `TrustGuard` with `ReconConfig(enable_ghostlog=True)`, or pass a shared `GhostLog`:

```python
from reconai import GhostLog, ReconConfig, TrustGuard

log = GhostLog()
guarded = TrustGuard(agent, ReconConfig(dry_run=True), ghostlog=log)
guarded.run("Your task")
print(log.to_list())
```

Stdout overlay (numbered lines under a `[GhostLog]` header):

```python
from reconai import print_ghostlog_timeline

print_ghostlog_timeline(guarded.ghostlog)
```

Use **`recon_step_line(n, "…")`** when you want the same prefix without a full timeline.

**LangChain:** `ReconCallbackHandler` can append tool/chain events when you pass `ghostlog=log` (or set `enable_ghostlog=True`). See the **[reconai-langchain](https://github.com/Trustbyrecon/reconai-langchain)** README for API details.
