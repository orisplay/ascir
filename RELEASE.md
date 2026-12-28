# ASCIR v1.0.0

This first formal software release combines the public research implementation
with a snapshot of the interactive investigation workbench.

- Research source commit `c0ad76a4103fbe97e80b0c76ead4bb5fc5723607`
- GitHub Pages source commit `9c0443107d93d11faf8dff1f48f7d3ba17c0ed1d`

## Run the archived workbench

From the extracted repository root run
`python3 -m http.server 8080 --bind 127.0.0.1 --directory workbench`
and open http://127.0.0.1:8080/ in a browser. Stop with Ctrl+C.

Try a peer outage and retry, compare two registry lookups, or inspect block 787.
The browser uses simulations and archived observations. It sends no live reports.
A committed routing decision does not demonstrate notification delivery.
The local live laboratory is outside this archive. See README.md for the
research implementation and its separate Fabric requirements.

Code is MIT licensed. Dataset and documentation are CC BY 4.0.
Cite the software using CITATION.cff and identify version 1.0.0.
