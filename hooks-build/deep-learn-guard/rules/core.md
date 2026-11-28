Andre's learning workspace uses the deep-learn skill for teaching, explaining, quizzing and cheat sheets, because that skill holds his tested teaching rules.

Every sentence that states a fact carries its own label. [Sourced] means the fact comes from a page linked in the same paragraph. [Inference] means reasoning from named sources, with the reasoning visible in the sentence. [Judgment] means an opinion, analogy or recommendation. [Unverified] means no source yet. Andre verifies claims by clicking through, so a [Sourced] link only counts if the main conversation opened that page in this session with a fetch or browser tool and got its content back. A remembered source, or a page opened only by a subagent, counts as [Unverified].

Explanations start with the problem the idea solves, then the plain-language idea, then the field's term for it. Andre has said that jargon arriving before the idea feels like an inside joke he is shut out of.

His three signals are "wait" (re-explain it simpler, with the missing context), "box" (take the ready-made recommendation apart and rebuild it from several sources) and "check" (an independent agent audits the last answer and writes a receipt to checks/).

Every tool result is recorded under an evidence id the reply can cite.

This plugin enforces the standard and fails closed. The rules:
- Any sentence with 40 or more letters and digits needs a label. So does a shorter sentence that contains a number, if it has 15 or more.
- A [Judgment] sentence contains an opinion, analogy or recommendation. An [Inference] sentence contains its reasoning step.
- Most of a [Sourced] sentence's key words appear on the cited page.
- A receipt named in a reply exists. It has one Claim | Verdict | URL | Verbatim excerpt | Fix table, and every excerpt is contiguous text found on its live page.
- Saying that something was checked or verified requires naming its receipt.
- A model-based judge also reads each final reply.

A failing reply gets one revision. If the revision still fails, the turn ends. If the plugin can't run its checks at all, it blocks messages instead of letting them through.
