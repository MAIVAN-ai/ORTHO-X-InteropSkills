# ORTHO-X VCU Gateway — architecture proposal

## Trust boundary
OrthoFlow requests a typed operation, not arbitrary clicks. A separate gateway authenticates the caller, verifies case binding, purpose, authorised role and exact site/application/runtime version, and enforces approved processing region, least privilege and destination. A request is never proof of authority. The model cannot grant itself access or edit policy.

Flow: OrthoFlow → InteropSkill contract → policy + identity → route → isolated adapter → independent verification → permitted Case Capsule reference or local draft + minimal audit event.

## Routing
Native API/FHIR/DICOMweb first; approved adapter or middleware second; VCU only if preferred mechanisms are explicitly technically unavailable and target/operation/version/data-flow are approved. MCP may wrap any method. Never fall back after denial or uncertain failure. Local derivation uses verified references only. No approved route means stop.

## Controls
Run per-task scoped access in isolated browser/desktop, read-only credentials with trusted authentication outside model context, allowlisted origins/actions and export destinations, bounded time/steps, cancellation and independent pre/postcondition checks. Use stable deterministic operations when available; model navigation only inside validated boundaries. Treat displayed instructions as untrusted. Limit screen/data exposure and block exfiltration. Hospital VM alone does not establish sovereign inference if screenshots are sent outside it.

## State and failure
RECEIVED → AUTHORIZED → CONTEXT_VERIFIED → ROUTE_SELECTED → EXECUTED → VERIFIED → RETURNED.
Unknown state, patient drift, denied access, unexpected UI, partial export, security warning or failed postcondition means BLOCKED, NEEDS_REVIEW or FAILED. Audit terminal outcome; failed audit sink means failure, not successful completion. Re-establish context before any authorised retry. No unconstrained retry. Source writes are outside scope.

## Evidence
Record source identity, revision/status, retrieval time, operation and adapter version, verification evidence, integrity hash when available, and review status. Use source references or minimum authorised content. Preserve distinction among source, machine extraction and clinical assertion. No screenshots as diagnostic source.

## Implementation pathway
0.1: specifications and pure routing reference (this package).
0.2: synthetic simulator, actual sandbox, independent validators and protected audit store.
0.3: hospital-authorised shadow mode compared with independently retrieved gold records.
0.4: supervised read-only deployment after validation and governance approval.

No real gateway, MCP service, EHR driver, FHIR/DICOM connector, identity service or production enforcement is supplied. The reference takes decisions from a fictional trusted controller and must not be used as a security boundary.
