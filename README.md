# measured-honesty-census (GitHub backing source: provider binding UNKNOWN)

This backing source is associated with [SZLHOLDINGS/measured-honesty-census](https://huggingface.co/spaces/SZLHOLDINGS/measured-honesty-census). Its provider source contract is not reverified. The source candidate explicitly shows UNKNOWN with no admitted receipt observations and no provider fetch. It does not establish live deployment parity.

## Scope and data boundary

This preview is non-clinical, does not accept clinical/patient/PHI/sensitive data, and does not evaluate medical decisions. No model execution, input submission, clinical or sensitive data processing, ranking, score, or receipt verification is implemented by this candidate. Historical entries are unverified transcriptions of the prior page.

## Local source entry point

The Dockerfile packages `app.py`, `static/`, and the existing tracked local hologram CSS and JavaScript into `static/`. The hologram is decorative navigation and viewport behavior only; it does not establish provider provenance. The app exposes `GET /`, `GET /api/census` (UNKNOWN), and `GET /healthz` (process liveness only). An existing compatible FastAPI/Uvicorn environment may run the source on loopback:
```bash
python -m uvicorn app:app --host 127.0.0.1 --port 7860
python -m unittest discover -s tests -p "test_*.py" -v
```
No container build, deployment, dependency upgrade, or provider call was qualified by this candidate.

## Alignment facts

The historical wiring receipt reported 13 text files and listed Dockerfile as skipped; Dockerfile is present in the inspected GitHub source. The historical Space card below does not establish current runtime, receipt verification, or parity.

Before admitting observations, obtain an owner-approved canonical publisher source, immutable census dataset revision and reviewed per-producer schema, verify exact source bytes and path, then test bounded positive denominators, error exclusion and explicit missing/degraded states. The current boundary admits nothing.

## Original backing README (verbatim, preserved)

> [object Object]

## Space card (from the Space README)

---
title: Measured Honesty Census
emoji: 📊
colorFrom: indigo
colorTo: green
sdk: docker
pinned: false
license: apache-2.0
---

<!-- SZL-ESTATE-CARD:v2:START -->
<p align="center"><a href="https://a-11-oy.com/"><img src="https://huggingface.co/spaces/SZLHOLDINGS/README/resolve/main/assets/estate-banner-v2.svg" alt="SZL Holdings — governed, receipted, verifiable" width="100%"></a></p>

**Control before action. Evidence after.**

[Product](https://a-11-oy.com) · [Proof](https://a11oy.net) · [GitHub](https://github.com/szl-holdings) · [HF org](https://huggingface.co/SZLHOLDINGS)
<!-- SZL-ESTATE-CARD:v2:END -->

# SZL Measured Honesty Census — who actually abstains?
<!-- HOLO3D:v1 -->
## SZL Holo-Stats 3D

![SZL Holo-Stats 3D](assets/holo_stats_3d.svg)

*Live hub metrics, isometric holo render, geometrically non-overlapping, 2026-11-26T23:33Z. Receipts: SZLHOLDINGS/wave-logs mesh/2026-11-26/ouroboros/holo3d-cards/*

<p align="center"><img src="https://huggingface.co/spaces/SZLHOLDINGS/measured-honesty-census/resolve/main/holo/banner.svg" alt="SZL Holo Banner"></p>


The cross-lab abstain census: frontier models measured on identical probes — who actually abstains.

---

## Status — measured live 2026-11-14

**RUNNING** on `cpu-basic` shared hardware · **Live:** <https://szlholdings-measured-honesty-census.hf.space> · deployed revision [`50ece1180a`](https://huggingface.co/spaces/SZLHOLDINGS/measured-honesty-census/tree/main)

## Estate provenance

🜂 **SZL Holdings estate artifact** — *the estate that receipts its own thinking.*

- Front door: <https://a-11-oy.com> · org: <https://huggingface.co/SZLHOLDINGS> · source: <https://github.com/szl-holdings>
- Doctrine v11 · Λ = Conjecture 1 (advisory) · estate honesty bus: <https://a-11-oy.com/api/a11oy/healthz>

## Honest limitations

- Shared `cpu-basic` hardware. No GPU or performance claims.
- This card describes function and measured status only — it is not itself a receipt. Verified estate receipts live on the tamper-evident chain and public datasets, not on this page.


---

## Hugging Face Space

See [SZLHOLDINGS/measured-honesty-census](https://huggingface.co/spaces/SZLHOLDINGS/measured-honesty-census) for the hosted project. Check its revision before comparing it with the files in this repository.
