# Sales Skills for AI Agents

Prepare a discovery call, turn the transcript into commitments and check whether a deal belongs in the forecast. Every recommendation should point back to something a buyer said or did.

**13 standalone [Agent Skills](https://agentskills.io/specification)** by [Smarketing Cloud](https://www.smarketingcloud.com/). Each includes a decision process, an output format and a worked example. Use a pasted brief, a redacted export or an authorised read-only connection. No account or API key required for the examples.

## Try it in a minute

Open [Turn a call into next steps](skills/meeting-recap/SKILL.md) and ask:

> Buyer: “We might review it on Friday.” Rep: “I’ll send the pricing sheet today.” Internal note: we can concede 5%. Draft a recap and flag the forecast risk.

**Buyer draft:** “I’ll send the pricing sheet today. Would Friday work for a review, or should we find another time?”

**Internal note:** Friday is tentative. The rep owns the pricing sheet. Confirm the meeting date before setting a task deadline. Keep the concession internal.

## Install

From an unpacked copy of this repository, list the skills and install one into your project with the [skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add . --list
npx skills add . --skill meeting-recap
```

From GitHub:

```sh
npx skills add digilab-team/sales-skills --list
npx skills add digilab-team/sales-skills --skill meeting-recap
```

Prefer a manual install? Copy the individual folder under `skills/` into `.agents/skills/` for Codex or `.claude/skills/` for Claude Code. Keep the folder name and `SKILL.md` together. Reload your agent and ask for the skill by name. You can also paste its instructions into a chat.

## Pick a workflow

- [Turn a call into next steps](skills/meeting-recap/SKILL.md) → [Qualify an opportunity](skills/deal-evidence/SKILL.md) → [Review the sales forecast](skills/pipeline-forecast/SKILL.md)
- [Decide who deserves attention](skills/account-priority/SKILL.md) → [Research a sales account](skills/account-brief/SKILL.md) → [Draft a first sales message](skills/outreach-draft/SKILL.md)
- [Run problem-led discovery](skills/discovery-call/SKILL.md) → [Map a buying committee](skills/stakeholder-map/SKILL.md) → [Build a buyer-led demo](skills/demo-story/SKILL.md)
- [Respond to a sales objection](skills/objection-review/SKILL.md) → [Check the economics of a deal](skills/business-case/SKILL.md) → [Work back from go-live](skills/mutual-close-plan/SKILL.md)

Pass the first result to the next skill as input. Each can also run independently. Keep the original sources attached so a hypothesis does not become a fact in the next step.

## All skills

| Decision | When to use it |
| --- | --- |
| [Decide who deserves attention](skills/account-priority/SKILL.md) | Use when prioritising named accounts or deciding which leads should get a sales conversation this week. |
| [Research a sales account](skills/account-brief/SKILL.md) | Use when preparing a concise company brief or testing a reason to reach out before a meeting. |
| [Draft a first sales message](skills/outreach-draft/SKILL.md) | Use when writing an individual prospecting email or a short follow-up grounded in a verified business signal. |
| [Run problem-led discovery](skills/discovery-call/SKILL.md) | Use when planning a discovery call, identifying missing buying evidence or preparing follow-up questions. |
| [Qualify an opportunity](skills/deal-evidence/SKILL.md) | Use when deciding whether a deal should advance, stay in stage, be recycled or be disqualified. |
| [Map a buying committee](skills/stakeholder-map/SKILL.md) | Use when a deal depends on one contact or the team needs a plan for finance, legal, technical and executive approval. |
| [Build a buyer-led demo](skills/demo-story/SKILL.md) | Use when designing a product demonstration or proof of concept around a buyer’s acceptance criteria. |
| [Turn a call into next steps](skills/meeting-recap/SKILL.md) | Use when turning meeting notes or a transcript into a buyer-facing recap and separate CRM notes. |
| [Respond to a sales objection](skills/objection-review/SKILL.md) | Use when a buyer raises price, timing, technical fit, trust or switching concerns. |
| [Check the economics of a deal](skills/business-case/SKILL.md) | Use when preparing a buyer business case, ROI calculation or proposal justification. |
| [Work back from go-live](skills/mutual-close-plan/SKILL.md) | Use when planning procurement, legal review, implementation and buyer commitments against a target date. |
| [Review the sales forecast](skills/pipeline-forecast/SKILL.md) | Use when preparing a forecast call, checking pipeline coverage or finding risky commitments and stale deals. |
| [Learn from lost and won deals](skills/win-loss-review/SKILL.md) | Use when reviewing closed opportunities, buyer interviews or recurring reasons for a stalled sales cycle. |

## Using real data

Start with the [sample handoff](examples/handoff.md). The [connection guide](CONNECTIONS.md) covers CSVs and the optional Smarketing Cloud MCP server. These instructions produce drafts and analyses; they do not enforce tool permissions.

## Quality and contributions

Run `python3 validate.py` for structural checks. For a behaviour check, give your agent a prompt from [evals.json](evals.json) without the expected answer and compare the result against the listed criteria. [Contributions](CONTRIBUTING.md) are welcome. [MIT licence](LICENSE).
