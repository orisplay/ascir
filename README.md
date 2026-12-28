# ASCIR - Agentic Supply-Chain Incident Routing

[![DOI for ASCIR 1.0.0](https://zenodo.org/badge/DOI/10.5281/zenodo.25725001.svg)](https://doi.org/10.5281/zenodo.25725001)

## [Launch the interactive ASCIR workbench →](https://orisplay.github.io/ascir/)

Simulate a peer outage, replay three committed Fabric transactions, or inspect
block 787 to see what an excluded organization can infer. The demo uses
synthetic scenarios and archived results. It sends no live reports.

[Browse the reference API fixtures](https://orisplay.github.io/ascir/api/index.json)

A forensic framework for detecting agentic-AI supply-chain compromises at the
artifact level and disseminating compromise notifications across jurisdictions
through a permissioned blockchain.

This repository contains the chaincode, network configurations, backend API,
investigator console, dataset, and experimental scripts for the ASCIR research
project. The work extends the BICIR cross-national cyber incident response model
with artifact-level compromise detection and a jurisdiction-aware routing policy
scoped to the organizations present on the channel, evaluated on a Hyperledger
Fabric 2.5.15 testbed at network sizes n = 2, 3, and 4.

## Status

Implemented and evaluated. The system runs end-to-end (investigator console →
multi-organization backend → four-organization Fabric network), and the four
reported metrics (detection accuracy, routing precision, broadcast-overhead
reduction, staged latency) have been measured on the testbed. A manuscript based
on this work is in preparation.

## Repository Structure

* `chaincode/` — Hyperledger Fabric chaincode in Go (registry, detection, SBA routing, enumeration)
* `backend/` — Node.js REST API wrapping chaincode invocations, one Fabric gateway per organization
* `frontend/` — React/Vite investigator console (check, register, report, route, registry browser)
* `dataset/` — Deterministic generator for the 45-component dataset + ground truth
* `experiments/` — Measurement harnesses (M1–M4) and the independent routing oracle
* `network/` — Network build notes (`scaling.md`) for n=2, n=3, n=4
* `scripts/` — One-command network build, teardown, experiment runner, and demo guide
* `analysis/` — Notebooks producing the paper figures

## Reproducing the testbed

The network build is automated:

    ./scripts/rebuild.sh 4        # bring up a 4-org network (also accepts 2 or 3)

See `scripts/RUNBOOK.md` for prerequisites, tunable parameters (chaincode
version, orderer batch timeout), and known gotchas, and `scripts/DEMO.md` for a
step-by-step end-to-end demo (network → backend → frontend → GUI walk-through).
The 45-component dataset is regenerated deterministically:

    python dataset/generate.py

**Note:** the build depends on Hyperledger `fabric-samples` (v2.5.15) and the
hand-built `addOrg4/` assets under `fabric-samples/test-network/`; see
`scripts/RUNBOOK.md` for the expected layout.

## License

See `LICENSE`. The code is released under the MIT License; the dataset and
documentation are released under CC-BY-4.0.

## Citation

[Version 1.0.0](https://doi.org/10.5281/zenodo.25725001) · [All versions](https://doi.org/10.5281/zenodo.25725000)

Aigbogun, O. O. (2026). ASCIR: Agentic Supply-Chain Incident Routing (Version 1.0.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25725001

For reproducibility, include the release tag or commit you used. [Citation metadata](CITATION.cff)

```bibtex
@misc{aigbogun2026ascir,
  author = {Aigbogun, Osayomore O.},
  title = {{ASCIR}: Agentic Supply-Chain Incident Routing},
  year = {2026},
  publisher = {Zenodo},
  version = {1.0.0},
  doi = {10.5281/zenodo.25725001},
  note = {Computer software},
  url = {https://doi.org/10.5281/zenodo.25725001}
}
```

## Contact

Osayomore O. Aigbogun - Department of Computer Science, Sam Houston State
University - ooa020@shsu.edu
