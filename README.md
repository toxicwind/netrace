# netrace — the network-racing pen

Everything that measures the estate's network lanes: phone↔PC transfer races,
latency probes, bandwidth matrices. Private product surface:
**nettrace.mildlyawesome.com** (tailnet-only).

## Products
- `products/netrace-cli` — the full-matrix phone→PC transfer race
  (wifi-nc wins at scale: 71 MB/s @ 200MB; adb-pull wins small; parallel adb
  streams don't scale — single mux; exec-out always a dog)

## Commands
1. Meta-permanence (save-all) — micro-merge, forward-only.
2. Evidence-only verdicts: every lane claim ships with a sha256-verified run.
