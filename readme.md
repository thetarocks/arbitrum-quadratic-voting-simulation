# Arbitrum quadratic-voting counterfactual pipeline

## Run locally in 2 commands

From a cloned checkout with Python 3.9+:

```sh
python3 -m pip install -r requirements.txt
python3 simulate.py
```

The second command queries the public Snapshot GraphQL API and can download hundreds of thousands of votes. It writes checkpoints to `raw_votes/`, a proposal manifest, `master_proposals_data.csv` and `reproducible_batch_results.csv`. It may take substantial time and depends on API availability; do not expect a quick offline demo. For a lightweight browser preview, open [the portfolio](https://yourcatalyst.in/#research).

## Question and public paper

How would the winning choice change if the same observed votes received square-root rather than linear token weight? See the [SSRN preprint](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7103878). Holding observed votes fixed is a counterfactual assumption; it does not model how a different rule changes participation or behavior.

## Archived grounding

The committed `proposals_manifest.json` contains **15 selected proposals**, with reported vote counts summing to **866,320**. Recorded `scores_total` ranges from **42.1 million to 240.5 million per proposal**. Counts across proposals may include repeat participants; scores are neither dollars nor unique token holdings. Metadata totals are distinct from the paper's processed ballot count.

Inspect every proposal ID, choice, timestamp, block and score in [the manifest](proposals_manifest.json). The portfolio publishes a [source-hashed aggregation](https://yourcatalyst.in/evidence/arbitrum-manifest-summary.json). Full frozen ballot CSVs are not committed, so the current repository alone is insufficient for an independent ballot-level replication of the paper.

## Under the hood

`simulate.py` selects closed `basic` / `single-choice` proposals → requests vote pages from `https://hub.snapshot.org/graphql` → checkpoints votes → maps choices and computes linear / square-root tallies → reports concentration and reconstruction differences.

Pagination uses `created_gt` on the last timestamp. If a full page ends inside a group of votes sharing a timestamp, later votes at that timestamp can be skipped. Reconstruction totals therefore matter; timestamp pagination should not be described as guaranteed exhaustive collection. A robust extension would explicitly handle equal-timestamp boundaries and archive a frozen raw-data release.

`get_data.py` is a separate earlier collection script. `simulate.py` contains the fuller counterfactual and concentration pipeline. Fetching current top proposals can change the selection relative to the committed manifest; preserve a frozen copy before rerunning if you want to compare results.

## Reproducibility boundaries

- The proposal selection is not representative of all DAO decisions.
- Metadata can be checked offline, but raw ballot reconstruction requires collection and source checks.
- The separate [Sybil boundary model](https://github.com/thetarocks/dao-sybil-resilience) assumes equal identity splits and fixed opposing votes; it is not an observed attack.
- The [main portfolio](https://github.com/thetarocks/catalyst-lab) contains the interactive site, analytical checks and explanations. No delegate endorsement or deployed governance change is claimed.

Documentation and portfolio work use coding assistance. Treat the source and assumptions as inspectable research-in-progress artifacts, not a production governance system.
