# P2P Judge
**Two stories. Evidence decides.**
Nigerian P2P traders lose money to fake receipts and incomplete payments.
Both sides submit claim + evidence link; GenLayer validators fetch evidence
and judge: buyer / seller / insufficient, with confidence + reasoning.

Live demo: https://raphaelc4.github.io/p2p-judge/

## Portal submission text
P2P Judge is an Intelligent Contract that judges Nigerian crypto P2P disputes
from submitted evidence. Buyer and seller each state their claim and link
evidence; validators independently fetch the evidence and an LLM checks for
fake receipts, amount/account mismatch, and incomplete payment. Verdict,
confidence, and reasoning are stored on-chain. Demo app included.

## Test in Studio
open_case("I sent 50000 naira, seller refused release",
"Seller says alert never entered", evidence_url, "", "50000")
then judge_case("case-1"), get_case("case-1").

## Limits
Verdict only, holds no funds. Cannot verify bank rails. Evidence quality decides.

## Deployment proof (Studio, 2026-12-31)
- Contract: 0xF3A519E3590F48e1E13d9cFd39AbBD35ceB193BF
- open_case tx: 0x635051fadfef324a97d4cc36165f4ffb7386c92c8bce11c560c1495f6285d018
- judge_case tx: 0x176ecec86aa7cbb38283d4219959617bc16ef7c39468d3ac41233e2e78dcde30
- Note: Clarke schema load failed in Studio UI; deployed on GenLayer Studio network.
