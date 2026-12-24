"""Tests for the isolated synthetic proof harness; stdlib unittest only."""
import unittest
from dataclasses import replace

from engine import AgentA, AgentB, ContractError, FormulaKernel, run_pipeline


class CompositionPathTests(unittest.TestCase):
    def test_valid_a_kernel_b_path(self):
        result = run_pipeline(
            {"text": "  NPS Core  "},
            source_locator="fixture://case/001",
            source_version="fixture-v1",
        )
        self.assertEqual(result.status, "SUCCESS")
        self.assertIsNone(result.error_code)
        self.assertEqual(result.output["result"]["normalized_text"], "nps core")
        self.assertEqual(result.consumer_call_count, 1)
        self.assertEqual(
            [event["step"] for event in result.audit],
            ["agent_a", "formula_kernel", "agent_b"],
        )
        self.assertEqual(result.audit[1]["status"], "ACCEPTED")
        self.assertEqual(len(result.audit[1]["input_hash"]), 64)
        self.assertEqual(len(result.audit[1]["output_hash"]), 64)

    def test_missing_source_is_rejected_before_consumer(self):
        result = run_pipeline(
            {"text": "valid text"},
            source_locator=None,
            source_version="fixture-v1",
        )
        self.assertEqual(result.status, "REJECTED")
        self.assertEqual(result.error_code, "E_PROVENANCE_MISSING")
        self.assertEqual(result.consumer_call_count, 0)
        self.assertEqual(result.audit[-1]["step"], "formula_kernel")
        self.assertEqual(result.audit[-1]["status"], "REJECTED")
        self.assertNotIn("agent_b", [event["step"] for event in result.audit])

    def test_missing_payload_field_is_rejected(self):
        result = run_pipeline({"not_text": "bad"})
        self.assertEqual(result.status, "REJECTED")
        self.assertEqual(result.error_code, "E_SCHEMA_INVALID")
        self.assertEqual(result.consumer_call_count, 0)

    def test_incompatible_input_version_is_rejected(self):
        package = {
            "schema_id": "demo.agent_a.output",
            "schema_version": "99.0.0",
            "producer": {"capability_id": "demo.agent_a", "version": "0.1.0"},
            "provenance": {
                "source_locator": "fixture://case/002",
                "source_version": "fixture-v1",
                "evidence_type": "SYNTHETIC_FIXTURE",
            },
            "payload": {"text": "text"},
        }
        with self.assertRaises(ContractError) as ctx:
            FormulaKernel().accept(package)
        self.assertEqual(ctx.exception.code, "E_VERSION_INCOMPATIBLE")

    def test_empty_text_fails_precondition(self):
        result = run_pipeline({"text": "   "})
        self.assertEqual(result.status, "REJECTED")
        self.assertEqual(result.error_code, "E_PRECONDITION_FAILED")
        self.assertEqual(result.consumer_call_count, 0)

    def test_consumer_rejects_direct_unchecked_input(self):
        with self.assertRaises(ContractError) as ctx:
            AgentB().consume(
                {"schema_id": "demo.agent_b.input", "payload": {"normalized_text": "x"}}
            )
        self.assertEqual(ctx.exception.code, "E_KERNEL_BYPASS")

    def test_tampered_accepted_body_fails_integrity_check(self):
        raw = AgentA().produce(
            {"text": "original"},
            source_locator="fixture://case/004",
            source_version="fixture-v1",
        )
        accepted = FormulaKernel().accept(raw)
        tampered = replace(
            accepted,
            canonical_body=accepted.canonical_body.replace("original", "tampered"),
        )
        with self.assertRaises(ContractError) as ctx:
            AgentB().consume(tampered)
        self.assertEqual(ctx.exception.code, "E_INTEGRITY_MISMATCH")

    def test_identical_input_and_versions_are_reproducible(self):
        payload = {"text": "  Repeatable VALUE "}
        first = run_pipeline(
            payload,
            source_locator="fixture://case/003",
            source_version="fixture-v1",
        )
        second = run_pipeline(
            payload,
            source_locator="fixture://case/003",
            source_version="fixture-v1",
        )
        self.assertEqual(first.status, second.status)
        self.assertEqual(first.output, second.output)
        self.assertEqual(first.audit, second.audit)
        self.assertEqual(
            first.audit[1]["output_hash"],
            second.audit[1]["output_hash"],
        )

    def test_only_synthetic_evidence_scope_is_accepted(self):
        package = {
            "schema_id": "demo.agent_a.output",
            "schema_version": "1.0.0",
            "producer": {"capability_id": "demo.agent_a", "version": "0.1.0"},
            "provenance": {
                "source_locator": "source://unknown",
                "source_version": "v1",
                "evidence_type": "PRIMARY_TEXT",
            },
            "payload": {"text": "text"},
        }
        with self.assertRaises(ContractError) as ctx:
            FormulaKernel().accept(package)
        self.assertEqual(ctx.exception.code, "E_EVIDENCE_SCOPE")


if __name__ == "__main__":
    unittest.main(verbosity=2)
