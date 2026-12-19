"""Illustrative synthetic routing; not a production security boundary."""
from dataclasses import dataclass
from pathlib import Path
import json

REGISTRY = {x["operation_id"]: x for x in json.loads(
    (Path(__file__).resolve().parents[1] / "policies/operation-registry.json").read_text()
)["operations"]}

@dataclass(frozen=True)
class TrustedSyntheticState:
    # In real infrastructure these must be independently established, never model assertions.
    synthetic: bool = False
    authorised: bool = False
    context_verified: bool = False
    trusted_binding: bool = False
    version_approved: bool = False
    audit_available: bool = False
    scope_allowed: bool = False
    native: str = "unknown"
    adapter: str = "unknown"
    vcu_approved: bool = False
    local_approved: bool = False
    verified_inputs: bool = False

def route(operation: str, state: TrustedSyntheticState) -> tuple[str, str]:
    op = REGISTRY.get(operation)
    if not op:
        return "none", "unknown-operation"
    if not all((state.synthetic, state.authorised, state.trusted_binding,
                state.version_approved, state.audit_available, state.scope_allowed)):
        return "none", "policy-block"
    if operation != "verify-patient-context" and not state.context_verified:
        return "none", "identity-block"
    if op["risk_class"] == "derive":
        if state.local_approved and state.verified_inputs:
            return "local", "verified-inputs"
        return "none", "unverified-local-inputs"
    if state.native == "available":
        return "native", "preferred"
    if state.native != "technically-unavailable":
        return "none", "native-denied-or-unknown"
    if state.adapter == "available":
        return "approved-adapter", "preferred-adapter"
    if state.adapter != "technically-unavailable":
        return "none", "adapter-denied-or-unknown"
    if state.vcu_approved:
        return "computer-use", "approved-technical-fallback"
    return "none", "no-approved-route"
