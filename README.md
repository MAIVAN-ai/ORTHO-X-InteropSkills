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

## GitHub
Create a repository such as MAIVAN-ai/ORTHO-X-InteropSkills; choose visibility and license intentionally. Upload the contents of this folder, not only the ZIP. Alternatively from this folder after creating an empty repository:

    git init -b main
    git add .
    git commit -m "Add proposed ORTHO-X InteropSkills v0.1.0"
    git remote add origin https://github.com/MAIVAN-ai/ORTHO-X-InteropSkills.git
    git push -u origin main

Adjust the remote to the repository you actually create. No licence is assigned pending MAIVAN's IP/distribution decision. No third-party clinical reference material is reproduced.

## Safety
No real patient data or credentials in the repo. No clinical decisions, live writes, orders or submissions. Actual healthcare deployment requires independent engineering, security, privacy, clinical validation and applicable regulatory assessment. Skills are guidance, not an enforcement boundary.

Context: https://maivan.ai/ortho-x-orthoflow-guiding-the-agentic-orthopaedic-patient-journey/
