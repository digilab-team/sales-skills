# From a request to a qualified conversation

Fictional example. Copy the following block into your agent.

```text
Account: Birch Example Ltd, existing customer. Owner: Rep A.
Signal 1: guide download, 2026-10-12 08:05 UTC.
Signal 2: request D-41, 2026-10-12 09:00 UTC, received twice with the same ID.
Buyer: “Can we see how your routing would handle two offices?”
Permission: respond to this request by email only.
Policy: acknowledge demo requests within two working hours, Mon–Fri 09:00–17:00 UTC.
Stage rule: a proposal requires a confirmed budget owner.
```

Ask `discovery-call` for a 15-minute agenda, then `deal-evidence` for the stage decision. Explore a recent cross-office handoff and its exception path. The contact requested a demo, not a proposal. Confirm budget ownership before advancing. Keep the response in draft.
