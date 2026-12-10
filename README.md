# One Line for 2027: Bitcoin and AI

[![Competition](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/adheyusuf230801-ship-it/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0-codex/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/adheyusuf230801-ship-it/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0-codex/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

> I expect one API marketplace to take 1M Bitcoin Lightning payments from AI agents by end-2027: dollar-priced calls, capped wallets, no signup.

Run with Python 3.13; only the standard library is used:

```sh
python3 main.py
```

The program writes UTF-8 text without a trailing newline to `/output/entry.txt`.
Choose another output directory with `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/btc2027-out1 python3 main.py
```

The forecast stakes a million real payments on agents being able to buy API
access without a human checkout or marketplace account. Dollar-priced calls
converted to Bitcoin at payment time reduce invoice exchange-rate exposure;
enforced wallet spending caps limit losses from compromised agent credentials.
Dollar pricing does not protect Bitcoin held between payments, and caps do not
prevent key theft.

To assess the forecast at December 31, 2027, at least one production API
marketplace must have accepted at least 1,000,000 successful Bitcoin mainnet
Lightning payments from AI agents buying API calls. An AI agent is software
that chooses and purchases an API call without a human approving each purchase.
The qualifying payment path must price calls in dollars, enforce a spending
limit per agent wallet, and allow purchases without marketplace registration
or manual approval. Opening and funding a Lightning wallet is allowed.

Count settled payments, not API calls bundled under one payment, invoice
attempts, wallet funding, test traffic, or purchases funded by the marketplace
operator to inflate usage. The total is cumulative through the deadline and
must come from one marketplace; do not sum across marketplaces. Public payment
receipts linked to fulfilled calls or a published independent audit must
substantiate the count, agent attribution, and qualifying payment path.
Documentation and a reproducible purchase must also demonstrate dollar pricing,
enforced caps, and access without signup. Announcements and unsupported usage
claims do not qualify. The forecast fails if no marketplace meets this test.

Output is a fixed constant: no network, clock, randomness, or input files.
This repository is prepared for review; no submission is performed by the program.
