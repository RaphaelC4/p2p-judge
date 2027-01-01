Title: P2P Judge - Nigerian P2P dispute evidence judge

Description:
Two traders, two stories. P2P Judge is an Intelligent Contract for Nigerian crypto P2P disputes: fake receipts, incomplete payment, amount mismatch and countdown pressure. Both sides submit claims and evidence URLs; validators fetch the evidence, an LLM judges who the evidence supports, and the verdict (buyer / seller / insufficient) is stored on-chain. Verdict only, no funds held. Honest limit: it judges submitted evidence text and cannot verify bank rails directly.

I built this from real P2P pain: converting USDT to naira under seller countdowns, incomplete payments when rates changed, and scam attempts. Season 1 builder, continuing in Season 2.

Repo: https://github.com/RaphaelC4/p2p-judge
Live demo: https://raphaelc4.github.io/p2p-judge/

Proof:
- Contract (GenLayer Studio): 0xF3A519E3590F48e1E13d9cFd39AbBD35ceB193BF
- open_case tx: 0x635051fadfef324a97d4cc36165f4ffb7386c92c8bce11c560c1495f6285d018
- judge_case tx: 0x176ecec86aa7cbb38283d4219959617bc16ef7c39468d3ac41233e2e78dcde30
- Demo case: NGN 50,000, buyer claims full payment, seller claims NGN 45,000 incomplete.
