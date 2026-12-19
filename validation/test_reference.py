import json
from pathlib import Path
from dataclasses import replace
import unittest
from reference.routing import route, TrustedSyntheticState, REGISTRY

BASE = TrustedSyntheticState(synthetic=True, authorised=True, context_verified=True,
    trusted_binding=True, version_approved=True, audit_available=True,
    scope_allowed=True, native="available", adapter="available", vcu_approved=True,
    local_approved=True, verified_inputs=True)
READ="retrieve-admission-report"
UNAVAILABLE="technically-unavailable"
class RouteTests(unittest.TestCase):
    def test_native_first(self): self.assertEqual(route(READ, BASE)[0], "native")
    def test_adapter_next(self): self.assertEqual(route(READ, replace(BASE,native=UNAVAILABLE))[0], "approved-adapter")
    def test_vcu_last(self): self.assertEqual(route(READ, replace(BASE,native=UNAVAILABLE,adapter=UNAVAILABLE))[0], "computer-use")
    def test_no_vcu_approval(self): self.assertEqual(route(READ, replace(BASE,native=UNAVAILABLE,adapter=UNAVAILABLE,vcu_approved=False))[0], "none")
    def test_native_denial_and_unknown(self):
        for status in ("denied","unknown","timeout","error"):
            with self.subTest(status=status): self.assertEqual(route(READ, replace(BASE,native=status))[0], "none")
    def test_adapter_denial_and_unknown(self):
        for status in ("denied","unknown","timeout","error"):
            with self.subTest(status=status): self.assertEqual(route(READ, replace(BASE,native=UNAVAILABLE,adapter=status))[0], "none")
    def test_fail_closed(self):
        for key in ("synthetic","authorised","context_verified","trusted_binding","version_approved","audit_available","scope_allowed"):
            with self.subTest(key=key): self.assertEqual(route(READ, replace(BASE,**{key:False}))[0], "none")
    def test_default_block(self): self.assertEqual(route(READ,TrustedSyntheticState())[0],"none")
    def test_unknown_operation(self): self.assertEqual(route("submit-surgical-order",BASE)[0],"none")
    def test_context_bootstrap(self): self.assertEqual(route("verify-patient-context",replace(BASE,context_verified=False))[0],"native")
    def test_context_requires_binding(self): self.assertEqual(route("verify-patient-context",replace(BASE,trusted_binding=False))[0],"none")
    def test_draft_local(self):
        for name in ("prepare-registry-draft","prepare-mdt-input-bundle"):
            self.assertEqual(route(name,BASE)[0],"local")
            self.assertEqual(route(name,replace(BASE,verified_inputs=False))[0],"none")
            self.assertEqual(route(name,replace(BASE,local_approved=False))[0],"none")
    def test_registry_and_skills_match(self):
        root=Path(__file__).resolve().parents[1]
        self.assertEqual(set(REGISTRY),{p.parent.name for p in (root/"skills").glob("*/SKILL.md")})
        for name,op in REGISTRY.items():
            with self.subTest(name=name):
                skill=(root/"skills"/name/"SKILL.md").read_text()
                self.assertTrue(skill.startswith("---\nname: "+name+"\n"))
                self.assertIn("## Acceptance scenarios",skill)
                self.assertFalse(op["write_to_source"])
                self.assertEqual(op["status"],"proposed")
    def test_contract_enums_match(self):
        root=Path(__file__).resolve().parents[1]
        for name in ("request","result","evidence"):
            d=json.loads((root/"schemas"/(name+".schema.json")).read_text())
            self.assertEqual(set(d["properties"]["operation_id"]["enum"]),set(REGISTRY))

if __name__=="__main__": unittest.main()
