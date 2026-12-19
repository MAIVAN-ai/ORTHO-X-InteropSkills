# ORTHO-X InteropSkills
**Governed interoperability operations for the Agentic Orthopaedic Patient Journey**

Version 0.1.0 · MAIVAN.ai concept package · 19 December 2026

> Native interoperability wherever possible. Validated computer use wherever necessary and authorised.

OrthoFlow should operate above heterogeneous hospital systems without replacing them. InteropSkills separates what clinical workflow reasoning requires from how authorised information is accessed.

This proposed synthetic-only package contains specifications and a limited reference policy, not a production connector, clinical validation result, regulatory approval or verified integration into an existing repository.

## Three proposed components
1. **ORTHO-X InteropSkills:** reusable specifications and operation contracts.
2. **ORTHO-X VCU Gateway:** future controlled execution layer (docs/VCU-GATEWAY.md).
3. **MAIVAN VCU Validation Framework:** proposed testing, acceptance and revalidation methodology (docs/VALIDATION-FRAMEWORK.md).

## Skills
- [Verify patient and encounter context](skills/verify-patient-context/SKILL.md) — context
- [Retrieve minimum necessary demographics](skills/retrieve-patient-demographics/SKILL.md) — read
- [Retrieve admission or referral report](skills/retrieve-admission-report/SKILL.md) — read
- [Retrieve radiology report and imaging references](skills/retrieve-imaging-report/SKILL.md) — read
- [Retrieve authorised laboratory observations](skills/retrieve-laboratory-results/SKILL.md) — read
- [Retrieve preoperative anaesthesiology assessment](skills/retrieve-anaesthesia-report/SKILL.md) — read
- [Retrieve operative documentation](skills/retrieve-operative-report/SKILL.md) — read
- [Retrieve discharge and transition summary](skills/retrieve-discharge-summary/SKILL.md) — read
- [Assemble MDT input references](skills/prepare-mdt-input-bundle/SKILL.md) — derive
- [Prepare local review-only registry draft](skills/prepare-registry-draft/SKILL.md) — derive

## Repository layout
- skills/ — individual SKILL.md specifications.
- schemas/ — request, result and evidence JSON Schema contracts.
- policies/ — proposed operation catalogue; no deployment permissions.
- reference/ — synthetic-only pure routing-policy example, no network or browser.
- validation/ — unit tests and synthetic scenario matrix.
- docs/ — gateway design, validation framework and references.

## Quick start
Python 3.10+ with no dependencies for the unit tests. Run from repository root:

    python -m unittest discover -s validation -v

The tests check a pure policy example, catalogue consistency and static skill structure. They do not operate an EHR, MCP server or computer-use agent.

## License

ORTHO-X InteropSkills is released under the GNU Affero General Public License v3.0 (AGPL-3.0). See the LICENSE file for the full licence terms.

The repository is intended to promote transparent, collaborative and model-independent development of governed interoperability operations for agentic healthcare.

The licence applies to the repository materials for which MAIVAN.ai holds the necessary licensing rights, including skill definitions, documentation, schemas, reference implementations and synthetic validation scenarios.

It does not grant rights to third-party clinical intellectual property, patient data, clinical images, hospital records, registry data, proprietary validation datasets, trademarks or separately licensed MAIVAN.ai enterprise components.

This repository contains research and development specifications and a synthetic-only reference implementation. It is not a clinically validated medical device or a production-ready hospital integration system.

Clinical deployment requires independent validation, appropriate authorisation, data governance, security assessment and compliance with applicable regulatory requirements.

Alternative commercial licensing arrangements may be available upon agreement with MAIVAN.ai PBC · Bluenaut Matching Services AG.

Copyright © 2026 MAIVAN.ai PBC · Bluenaut Matching Services AG.

## Safety
No real patient data or credentials in the repo. No clinical decisions, live writes, orders or submissions. Actual healthcare deployment requires independent engineering, security, privacy, clinical validation and applicable regulatory assessment. Skills are guidance, not an enforcement boundary.

Context: 
https://maivan.ai/2026/12/19/from-interoperable-to-agentic-hospitals-validated-computer-use-as-a-new-frontier-in-surgical-intelligence/
 — 
https://maivan.ai/ortho-x-orthoflow-guiding-the-agentic-orthopaedic-patient-journey/
