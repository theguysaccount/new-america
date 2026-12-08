# Governance Charter — New America Open-Source Civic Workspace

**New America** is a nonpartisan, public-domain open-source workspace for collaboratively drafting, redlining, stress-testing, and publishing ready-to-introduce federal and state legislation.

This charter establishes how decisions are made so the repository remains **open to every voice, resistant to faction or lobbyist capture, and grounded in verifiable statutory reality**.

---

## 1. Core Principles

1. **Public Domain by Default (`CC0 1.0`)**: Every bill, amendment, and policy brief merged into this repository belongs to the public. Any citizen, civic group, state legislator, ballot coalition, or Member of Congress may copy, adapt, or introduce any draft without permission or attribution requirements.
2. **Voice Is Never Sold**: Influence in this workspace is never tied to financial donations, token holdings, corporate sponsorship, or institutional prestige. Arguments are evaluated solely on statutory accuracy, empirical grounding, and cross-perspective durability.
3. **Bridging Consensus Over Loudest Faction**: Borrowing from Taiwan’s **vTaiwan / Polis** bridging-consensus methodology and Stanford’s **Deliberative Polling**, proposals advance not by simple partisan upvoting, but by demonstrating that they resolve real objections across multiple stakeholder groups.
4. **Mandatory Trade-Off Honesty**: No bill may be merged without a balanced **Non-Statutory Explanatory Memorandum** explicitly documenting:
   - Existing U.S. Code / State Code baseline (never restating existing law as new);
   - Concentrated costs vs. dispersed benefits;
   - The strongest substantive objections raised by critics and affected industries or communities.
5. **Single-Subject Discipline**: Every bill targets one clear structural bottleneck. Bundling unrelated ideological riders into omnibus packages is prohibited.

---

## 2. Lifecycle of a Bill or Amendment

Every legislative vehicle moves through five transparent stages tracked via GitHub labels:

| Stage | Label | Requirements to Advance |
|---|---|---|
| **1. Problem Discovery** | `stage:problem` | Filed via GitHub Issue citing empirical evidence, affected communities, and why the status quo stalls (collective-action or structural diagnosis). |
| **2. Discussion Draft** | `stage:draft` | Pull Request adding statutory text anchored to real U.S. Code / state citations + an initial balanced Explanatory Memorandum. |
| **3. Adversarial Red-Team** | `stage:red-team` | Open review period (minimum 7 days) specifically soliciting edge cases, legal/constitutional defects, unintended economic costs, and affected-community feedback via `flag-tradeoff-or-risk` Issues. |
| **4. Bridging Revision** | `stage:bridging` | Author or contributors incorporate narrow guardrails addressing legitimate second-order risks—or document clearly in the Memo why an objection remains an irreconcilable value trade-off. |
| **5. Release Packet** | `stage:release` | Merged to `main`, auto-compiled into a GPO-style line-numbered PDF (`pdfs/`) + diffable Markdown (`bills/`), tagged with a semantic version (e.g., `v1.1.0`), and ready for legislative handoff or state-level forking. |

---

## 3. Anti-Capture & Anti-Astroturfing Safeguards

Lessons from open-source DAOs, digital consultations, and legislative lobbying show that open repos can be gamed by coordinated factions or bots. To prevent capture:

- **Reasoning Beats Vote Counts**: Reaction emojis (`:+1:` / `:-1:`) and repetitive "me too" comments never override documented legal defects or unaddressed stakeholder harms. Maintainers evaluate *unique substantive arguments*, not raw comment volume.
- **Conflict-of-Interest Disclosure**: Contributors representing a regulated industry, trade association, labor union, PAC, or advocacy organization are expected to disclose that affiliation clearly in their Issue or PR—not to exclude their input (domain experts spot real edge cases), but to ensure total transparency.
- **Forking Is a Feature, Not a Bug**: If two coalitions reach a genuine philosophical impasse (for example, technology-neutral permitting vs. clean-only permitting, or federal preemption vs. state-floor repair rights), either group may maintain a clearly named **state fork** or **alternative bill variant** under `bills/variants/` with its own trade-off memo, rather than fighting an endless edit war.

---

## 4. Expanding Participation Beyond GitHub

GitHub is ideal for exact line-by-line legislative version control, but most Americans do not use Git. To make sure *everyone* has a voice:

1. **Plain-Language Mirroring**: Every bill pairs formal statutory language with a plain-English 1-page Explanatory Memorandum and downloadable PDF readable by any citizen or town-hall group.
2. **Bridging Polls & Offline Town Halls**: Maintainers and local chapters are encouraged to run accessible **Polis** sentiment maps, local library/community listening sessions, and stratified **Deliberative Polling** workshops—translating community insights directly into attributed GitHub Issues and Pull Requests.
3. **Open Books Data Integration**: Transparency provisions across bills are designed to output open public-domain CSV/JSON feeds compatible with civic portals such as ACP’s Open Books site and nonpartisan budget/spending trackers, closing the loop between *passing laws* and *verifying outcomes*.
