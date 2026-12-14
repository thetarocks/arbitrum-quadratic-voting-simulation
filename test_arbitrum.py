import json
import unittest
from unittest.mock import patch

import pandas as pd

from recover_ballots import fetch_votes


class ArbitrumTests(unittest.TestCase):
    def test_shared_timestamp(self):
        votes = [{"id": str(i), "created": 10} for i in range(1001)]
        pages = [votes[:1000], votes[:1000], votes[1000:], [{"id": "last", "created": 11}]]
        with patch("recover_ballots.request_graphql", side_effect=pages) as query:
            result = fetch_votes({"id": "sample", "votes": 1002})
        self.assertEqual(len(result), 1002)
        self.assertEqual(query.call_args_list[2].args[1]["skip"], 1000)
        self.assertEqual(query.call_args.args[1]["after"], 10)

    def test_archive(self):
        with open("proposals_manifest.json") as stream:
            ids = [p["id"] for p in json.load(stream)]
        audit = pd.read_csv("archive/recovery_audit.csv").set_index("proposal_id")
        rows = pd.read_csv("archive/square_root.csv").set_index("proposal_id")
        results = pd.read_csv("archive/proposal_results.csv").set_index("proposal")
        self.assertEqual(list(rows.index), ids)
        self.assertEqual(audit.expected_votes.sum(), 866320)
        self.assertEqual(rows.raw_records.sum(), 866324)
        self.assertEqual(rows.positive_power_records.sum(), 866319)
        self.assertTrue(rows.raw_records.equals(audit.recovered_votes))
        self.assertTrue(rows.validated.equals(audit.validation_passed))
        self.assertEqual(rows.validated.sum(), 14)
        self.assertEqual(rows.outcome_changed.sum(), 4)
        self.assertEqual(rows[rows.validated].outcome_changed.sum(), 3)
        self.assertTrue(rows.runner_up_k.equals(results.runner_up_threshold))
        self.assertTrue(rows.global_k.equals(results.global_single_wallet_threshold))
        self.assertEqual(len(pd.read_csv("archive/winner_transitions.csv")), 6)
