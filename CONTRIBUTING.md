# Contributing

Choose one decision a practitioner needs to make. Add `skills/<lowercase-hyphenated-name>/SKILL.md` with a matching name, a specific trigger, evidence requirements, numbered steps, output and fictional example. Include a situation where the agent should withhold a recommendation. Keep each skill usable on its own.

Add the README link and an `evals.json` prompt and expectation matching the worked example. Run `python3 validate.py` and try an additional unseen example. Report the agent, input and any failure in your pull request. Use only original or appropriately licensed material and fictional data. Never include CRM exports, access tokens or customer conversations.
