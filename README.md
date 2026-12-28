# ASCIR routing explorer

Static demo for https://orisplay.github.io/ascir/ using the [public ASCIR source](https://github.com/orisplay/ascir/tree/ec7eb409fba1c366ae9d1a4407e1f36ce2b2219c). The 33 JSON responses are computed by experiments/sba_reference.py from experiments/scenarios/routing_core.json for channel sizes 2, 3 and 4. This site handles synthetic data only. No Fabric credentials or transactions are involved.

Use GET api/index.json or GET api/fin_single-4.json relative to the site root. Run python3 -m http.server 8000 locally to test. To regenerate data from a checkout of the cited revision run python3 build.py /path/to/ascir.

