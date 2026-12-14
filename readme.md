# Arbitrum quadratic voting simulation

What changes if each wallet keeps its observed choice but receives the square root of its Snapshot voting power? **Three of 14 validated proposals changed winners.** Including the provisional Grants result gives four of 15. This is a fixed-ballot counterfactual for a selected high-turnout sample.

| Proposal | Linear winner | Square-root winner | Recovery |
|---|---|---|---|
| ACryptoS LTIPP | Abstain | For | Passed |
| Arbitrum Coalition | Do Not Fund The Coalition | Fund The Coalition | Passed |
| Security Enhancement | Against | For | Passed |
| Grants Milestone 1 | For | Against | Provisional |

## Inspect the December 10, 2026 recovery

Use Python 3.9+ from the repository root. The default report runs offline after installation.

```sh
python3 -m pip install -r requirements.txt
python3 simulate.py
python3 -m unittest
```

The [fixed manifest](proposals_manifest.json) reports 866,320 votes. The [recovery audit](archive/recovery_audit.csv) counts 866,324 records. Five have zero power, leaving **866,319 positive-power ballots** for the analysis. Counts can include the same wallet on multiple proposals.

Grants had 49,535 records against 49,531 expected and about 7.738 excess voting power. The discrepancy remains unresolved. The audit checks counts, duplicate IDs and wallets, choices, voting power, and total and per-choice reconstruction errors. Passing these checks does not guarantee historical completeness.

- [Square-root results](archive/square_root.csv) include named choices, validation flags and the inputs to the [Sybil analysis](https://github.com/thetarocks/dao-sybil-resilience).
- [Proposal results](archive/proposal_results.csv) use one-based choice IDs and report linear concentration, both margins and thresholds. Mean linear Gini was 0.995015.
- [Rule summaries](archive/frontier_summary.csv) cover 101 exponents from 0 to 1 in steps of 0.01, with separate validated and full samples. The [six winner transitions](archive/winner_transitions.csv) are grid intervals.

## Recompute from ballots

Run `python3 recover_ballots.py` (also available as `python3 get_data.py`). This can take a long time. It queries Snapshot for the fixed IDs, rechecks every full page’s final timestamp, deduplicates by vote ID and reuses per-proposal checkpoints in `recovered_ballots/`. Start in a fresh checkout for a new download. The live API may return different records.

Recovery exits unsuccessfully if any check fails. Inspect `recovered_ballots/recovery_audit.csv` before proceeding. The December run flagged Grants. To retain reviewed provisional results alongside the validated subset, run these commands separately after review.

```sh
python3 simulate.py --recompute
python3 extend_research.py
```

The first runs `governance_frontier.py` and writes the full grid, square-root export and figures to `governance_frontier/`. The second writes proposal diagnostics and transitions to `research_extension/`. Archived results stay separate. Raw wallet records are excluded from Git.

[Working paper](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7103878). The model holds participation, delegation and choices fixed. It cannot predict how voters would respond to a different rule.
