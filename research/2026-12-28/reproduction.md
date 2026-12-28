# Reproduction

From a checkout, run `python3 research/2026-12-28/reproduce.py /path/to/PublicUseWaybillSample2008.zip` using the original official ZIP; SHA256 of PUB08A is asserted. This recreates nine synthetic SOC cases, weighted zero rates, nine leave-one-out scores and the prior-delivery byte audit. Run `python3 research/2026-12-28/pharma-protocol.py` for three synthetic task-isolation cases. No production or clinical deployment.

The original ZIP is not bundled. Source: https://www.stb.gov/wp-content/uploads/PublicUseWaybillSample2008.zip . The historical file is unchanged. Browser evidence in browser-check.json is author testing, not independent review.
