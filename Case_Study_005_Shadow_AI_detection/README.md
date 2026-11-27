# OpenVals Case Study 005 — Shadow AI Identification

**OpenVals — A DrPinnacle Initiative** | Engineering AI Trust. Measuring Enterprise Value.

Reproducible research on enterprise AI discovery, unauthorized AI usage, explainable detection, AI asset inventory, governance and telemetry-based assurance.

## Evidence
100,000 seeded synthetic events; actual Python execution. Shadow AI: 7,021 TP, 6,290 FN, 0 FP, 86,689 TN. Precision 100%, recall 52.75%, F1 69.06%, accuracy 93.71%. Zero false positives is a generator artifact: non-AI assets are always approved. This is not a production benchmark. The approval registry is assumed accurate. Unknown approval is review, not positive. No customer data or live OpenVals integration.

## Reproduce
Python 3.10+, standard library only. From this directory:

```sh
python study.py
python verify.py
python -m unittest -v
python api.py
```
Open demo.html for the interactive ontology and scenario simulation. The demo is illustrative, not connected to the API. Results are overwritten on rerun; timing varies. `results/metrics.json` contains E01–E14, `raw.jsonl` contains baseline decisions. Ablation and missing-source results can be regenerated. The verifier independently checks baseline confusion counts only.

## Method
Ground truth is assigned from generated asset type and approval state before observable indicators are generated. Indicators depend on source, type, catalog coverage and noise. Detector uses domain, signature or process indicators plus approval; no ground-truth fields are used by the decision function. E03–E06 measure shadow classification within selected asset categories. E08–E10 are structural checks, not independent evidence of explanation quality or risk validity. Wilson intervals describe fixture counts only, not enterprise population uncertainty. DLP indicators are simulated, not evidence of leakage. E11 measures local in-memory execution, not end-to-end latency.

## Enterprise application
Use authorized metadata, reconcile approval records, investigate unknowns, validate independently labeled findings, and establish a remediation workflow. See docs/pilot.md and docs/enablement.md. No live connector or production integration is claimed.

## Publication
Copy this directory into the repository. Add the row in docs/index-entry.md to the current root README; do not replace the live index. Confirm licensing with the repository owner before publishing. Cite the commit, seed and dataset hash.
