"""Isolated engineering proof only; not an NPS production implementation.

This harness demonstrates a deterministic A -> Formula Kernel -> B path,
explicit contract checks, rejection semantics, provenance, and content hashes.
It uses only the Python standard library and synthetic fixtures.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Any


INPUT_SCHEMA_ID = "demo.agent_a.output"
INPUT_SCHEMA_VERSION = "1.0.0"
OUTPUT_SCHEMA_ID = "demo.agent_b.input"
OUTPUT_SCHEMA_VERSION = "1.0.0"
FORMULA_ID = "demo.text_normalization"
FORMULA_VERSION = "0.1.0"
_KERNEL_SEAL = object()


def canonical_json(value: Any) -> str:
    """Canonical serialization profile for this demo only."""
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    )


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def content_hash(value: Any) -> str:
    return sha256_text(canonical_json(value))


class ContractError(Exception):
    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code
        self.message = message


@dataclass(frozen=True)
class AcceptedEnvelope:
    """Kernel-issued envelope. This is an in-process guard, not a security boundary."""
    canonical_body: str
    input_hash: str
    output_hash: str
    formula_id: str
    formula_version: str
    _seal: object


@dataclass(frozen=True)
class RunResult:
    status: str
    output: dict[str, Any] | None
    error_code: str | None
    audit: tuple[dict[str, Any], ...]
    consumer_call_count: int


class AgentA:
    capability_id = "demo.agent_a"
    version = "0.1.0"

    def produce(
        self,
        payload: Any,
        *,
        source_locator: str | None,
        source_version: str | None,
    ) -> dict[str, Any]:
        return {
            "schema_id": INPUT_SCHEMA_ID,
            "schema_version": INPUT_SCHEMA_VERSION,
            "producer": {
                "capability_id": self.capability_id,
                "version": self.version,
            },
            "provenance": {
                "source_locator": source_locator,
                "source_version": source_version,
                "evidence_type": "SYNTHETIC_FIXTURE",
            },
            "payload": payload,
        }


class FormulaKernel:
    formula_id = FORMULA_ID
    formula_version = FORMULA_VERSION

    def accept(self, package: dict[str, Any]) -> AcceptedEnvelope:
        if not isinstance(package, dict):
            raise ContractError("E_SCHEMA_INVALID", "package must be an object")

        required = {"schema_id", "schema_version", "producer", "provenance", "payload"}
        missing = sorted(required - package.keys())
        if missing:
            raise ContractError(
                "E_SCHEMA_INVALID", "missing top-level fields: " + ", ".join(missing)
            )

        if package["schema_id"] != INPUT_SCHEMA_ID:
            raise ContractError("E_SCHEMA_INVALID", "unexpected input schema_id")
        if package["schema_version"] != INPUT_SCHEMA_VERSION:
            raise ContractError("E_VERSION_INCOMPATIBLE", "unsupported input schema version")

        producer = package["producer"]
        if not isinstance(producer, dict) or not producer.get("capability_id") or not producer.get("version"):
            raise ContractError("E_SCHEMA_INVALID", "producer identity/version is required")

        provenance = package["provenance"]
        if not isinstance(provenance, dict):
            raise ContractError("E_PROVENANCE_MISSING", "provenance must be an object")
        if not isinstance(provenance.get("source_locator"), str) or not provenance["source_locator"].strip():
            raise ContractError("E_PROVENANCE_MISSING", "source_locator is required")
        if not isinstance(provenance.get("source_version"), str) or not provenance["source_version"].strip():
            raise ContractError("E_PROVENANCE_MISSING", "source_version is required")
        if provenance.get("evidence_type") != "SYNTHETIC_FIXTURE":
            raise ContractError(
                "E_EVIDENCE_SCOPE",
                "this proof harness accepts only explicitly labeled synthetic fixtures",
            )

        payload = package["payload"]
        if not isinstance(payload, dict) or not isinstance(payload.get("text"), str):
            raise ContractError("E_SCHEMA_INVALID", "payload.text must be a string")
        if not payload["text"].strip():
            raise ContractError("E_PRECONDITION_FAILED", "payload.text must not be empty")

        input_hash = content_hash(package)
        normalized = payload["text"].strip().casefold()
        if not isinstance(normalized, str) or not normalized:
            raise ContractError("E_POSTCONDITION_FAILED", "normalized_text must be non-empty text")

        body = {
            "schema_id": OUTPUT_SCHEMA_ID,
            "schema_version": OUTPUT_SCHEMA_VERSION,
            "producer": {
                "capability_id": "formula_kernel",
                "version": self.formula_version,
            },
            "provenance": {
                "source_locator": provenance["source_locator"],
                "source_version": provenance["source_version"],
                "evidence_type": provenance["evidence_type"],
                "transformations": [
                    {
                        "formula_id": self.formula_id,
                        "formula_version": self.formula_version,
                        "operation": "strip_then_casefold",
                    }
                ],
            },
            "payload": {"normalized_text": normalized},
        }
        canonical_body = canonical_json(body)
        output_hash = sha256_text(canonical_body)
        return AcceptedEnvelope(
            canonical_body=canonical_body,
            input_hash=input_hash,
            output_hash=output_hash,
            formula_id=self.formula_id,
            formula_version=self.formula_version,
            _seal=_KERNEL_SEAL,
        )


class AgentB:
    capability_id = "demo.agent_b"
    version = "0.1.0"

    def __init__(self) -> None:
        self.call_count = 0

    def consume(self, accepted: AcceptedEnvelope) -> dict[str, Any]:
        if not isinstance(accepted, AcceptedEnvelope) or accepted._seal is not _KERNEL_SEAL:
            raise ContractError(
                "E_KERNEL_BYPASS",
                "Agent B accepts only a FormulaKernel-issued envelope",
            )
        if sha256_text(accepted.canonical_body) != accepted.output_hash:
            raise ContractError("E_INTEGRITY_MISMATCH", "accepted output hash does not match body")

        body = json.loads(accepted.canonical_body)
        if body.get("schema_id") != OUTPUT_SCHEMA_ID:
            raise ContractError("E_SCHEMA_INVALID", "unexpected downstream schema")
        if body.get("schema_version") != OUTPUT_SCHEMA_VERSION:
            raise ContractError("E_VERSION_INCOMPATIBLE", "unsupported downstream schema version")
        value = body.get("payload", {}).get("normalized_text")
        if not isinstance(value, str) or not value:
            raise ContractError("E_POSTCONDITION_FAILED", "downstream payload is invalid")

        self.call_count += 1
        return {
            "status": "CONSUMED",
            "result": {"normalized_text": value},
            "accepted_output_hash": accepted.output_hash,
        }


def run_pipeline(
    payload: Any,
    *,
    source_locator: str | None = "fixture://case/001",
    source_version: str | None = "fixture-v1",
) -> RunResult:
    """Run the synthetic A -> Kernel -> B path with deterministic audit events."""
    agent_a = AgentA()
    kernel = FormulaKernel()
    agent_b = AgentB()
    audit: list[dict[str, Any]] = []

    package = agent_a.produce(
        payload,
        source_locator=source_locator,
        source_version=source_version,
    )
    audit.append({
        "step": "agent_a",
        "status": "PRODUCED",
        "output_hash": content_hash(package),
        "evidence_type": "SYNTHETIC_FIXTURE",
    })

    try:
        accepted = kernel.accept(package)
    except ContractError as exc:
        audit.append({
            "step": "formula_kernel",
            "status": "REJECTED",
            "error_code": exc.code,
            "input_hash": content_hash(package),
        })
        return RunResult(
            status="REJECTED",
            output=None,
            error_code=exc.code,
            audit=tuple(audit),
            consumer_call_count=agent_b.call_count,
        )

    audit.append({
        "step": "formula_kernel",
        "status": "ACCEPTED",
        "formula_id": accepted.formula_id,
        "formula_version": accepted.formula_version,
        "input_hash": accepted.input_hash,
        "output_hash": accepted.output_hash,
    })

    try:
        output = agent_b.consume(accepted)
    except ContractError as exc:
        audit.append({
            "step": "agent_b",
            "status": "REJECTED",
            "error_code": exc.code,
        })
        return RunResult(
            status="REJECTED",
            output=None,
            error_code=exc.code,
            audit=tuple(audit),
            consumer_call_count=agent_b.call_count,
        )

    audit.append({
        "step": "agent_b",
        "status": "CONSUMED",
        "input_hash": accepted.output_hash,
        "output_hash": content_hash(output),
    })
    return RunResult(
        status="SUCCESS",
        output=output,
        error_code=None,
        audit=tuple(audit),
        consumer_call_count=agent_b.call_count,
    )
