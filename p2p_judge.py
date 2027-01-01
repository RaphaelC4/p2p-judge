# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
from genlayer import *
import json

# P2PJudge - Nigerian P2P dispute evidence judge.
# Two traders submit claims + evidence URLs. Validators fetch evidence,
# LLM judges who the evidence supports. Verdict only; no funds held.
# Honest limit: judges submitted evidence text, cannot verify bank rails.
# Storage: scalar str fields only, cases kept as one JSON document.

class P2PJudge(gl.Contract):
    owner: str
    case_count: str
    cases_doc: str

    def __init__(self):
        self.owner = str(gl.message.sender_address)
        self.case_count = "0"
        self.cases_doc = "{}"

    @gl.public.write
    def open_case(self, buyer_claim: str, seller_claim: str,
                  buyer_evidence_url: str, seller_evidence_url: str,
                  amount_ngn: str) -> str:
        assert len(buyer_claim) > 10, "buyer claim too short"
        assert len(seller_claim) > 10, "seller claim too short"
        count = int(self.case_count) + 1
        self.case_count = str(count)
        case_id = "case-" + str(count)
        cases = json.loads(self.cases_doc)
        cases[case_id] = {
            "buyer_claim": buyer_claim[:2000],
            "seller_claim": seller_claim[:2000],
            "buyer_evidence_url": buyer_evidence_url[:500],
            "seller_evidence_url": seller_evidence_url[:500],
            "amount_ngn": amount_ngn[:50],
            "status": "open", "verdict": "", "confidence": "",
            "reasoning": "", "opened_by": str(gl.message.sender_address),
        }
        self.cases_doc = json.dumps(cases, sort_keys=True)
        return case_id

    @gl.public.write
    def judge_case(self, case_id: str) -> str:
        cases = json.loads(self.cases_doc)
        assert case_id in cases, "unknown case"
        case = cases[case_id]
        assert case["status"] == "open", "already judged"
        bc = case["buyer_claim"]
        sc = case["seller_claim"]
        bu = case["buyer_evidence_url"]
        su = case["seller_evidence_url"]
        amt = case["amount_ngn"]

        def leader_fn():
            def fetch(url):
                if not url.startswith("http"):
                    return "(no evidence url)"
                try:
                    return gl.nondet.web.get(url).body.decode("utf-8")[:3000]
                except Exception:
                    return "(evidence fetch failed)"
            task = (
                "You are an impartial judge for a Nigerian crypto P2P dispute.\n"
                "Amount: NGN " + amt + "\n"
                "Buyer claim: " + bc + "\n"
                "Buyer evidence: " + fetch(bu) + "\n"
                "Seller claim: " + sc + "\n"
                "Seller evidence: " + fetch(su) + "\n"
                "Judge ONLY on the evidence above. Watch for: fake transfer "
                "receipts, amount/account-name mismatch, countdown pressure, "
                "incomplete payment, third-party payment. If evidence is "
                "insufficient, say insufficient.\n"
                "Respond ONLY valid JSON: "
                '{"verdict":"buyer"|"seller"|"insufficient",'
                '"confidence":"low"|"medium"|"high",'
                '"reasoning":"one sentence"}'
            )
            raw = gl.nondet.exec_prompt(task).replace("```json", "").replace("```", "")
            data = json.loads(raw)
            assert data["verdict"] in ("buyer", "seller", "insufficient")
            return json.dumps(data, sort_keys=True)

        def validator_fn(leader_result) -> bool:
            if not isinstance(leader_result, gl.vm.Return):
                return False
            try:
                mine = json.loads(leader_fn())
                leader = json.loads(leader_result.calldata)
                return leader["verdict"] == mine["verdict"]
            except Exception:
                return False

        result = json.loads(gl.vm.run_nondet_unsafe(leader_fn, validator_fn))
        case["status"] = "judged"
        case["verdict"] = result["verdict"]
        case["confidence"] = result.get("confidence", "low")
        case["reasoning"] = result.get("reasoning", "")[:500]
        cases[case_id] = case
        self.cases_doc = json.dumps(cases, sort_keys=True)
        return json.dumps(result, sort_keys=True)

    @gl.public.view
    def get_case(self, case_id: str) -> str:
        cases = json.loads(self.cases_doc)
        if case_id in cases:
            return json.dumps(cases[case_id], sort_keys=True)
        return "{}"

    @gl.public.view
    def get_case_count(self) -> str:
        return self.case_count

    @gl.public.view
    def get_owner(self) -> str:
        return self.owner
