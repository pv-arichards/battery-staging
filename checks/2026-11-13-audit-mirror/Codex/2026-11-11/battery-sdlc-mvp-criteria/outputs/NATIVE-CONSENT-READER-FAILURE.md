# Native review consent-reader failure

**Jackson approved the review. The tool cannot validate his Codex message.** Do not ask him for another Yes. No new Workflow/model review began, and the approved one-review scope is not a harness-repair or guard-bypass grant. Sources: [actual approval](../work/native-review-resume-human-approval.json), [exact source U6060](SESSION-REQUESTS.md#u6060), [actual refusal](../work/native-review-resume-refusal-source.json). ˢʳᶜ

## Attempt and direct evidence

Command: `python3 -I /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/tools/train_ledger.py resume --run 2026-11-12-e580c57f --answer review-again --words Yes.`

Actual exit: 1. The refusal reports `tool fault`, harvest exit 3, and no log changed since the prior blocked row. It explicitly says: “This is not a problem with his words. The agent should fix or report the tool, not ask him again.” This attempt did not write a successful resume or invoke Workflow. Source: [retained tool output](../work/native-review-resume-refusal-source.json). ˢʳᶜ

The exact human answer is `Yes.` at original public user record U6060, after the clarification at U6041. The Codex app also returned that user message with message ID `01a1d074-6312-77d0-a653-e1d47fd60f24`. These are retained source facts; neither a local note nor a translated Claude message substitutes for the train's required check. Sources: [original requests](SESSION-REQUESTS.md#u6060), [app-source approval](../work/native-review-resume-human-approval.json). ˢʳᶜ

## Reproduced boundary

- The production reader's configured default roots are Claude transcript folders, not Codex's original session logs. Source: `harvest_his_words.py:37`, [diagnostic receipt](../work/native-consent-reader-diagnosis.json). ˢʳᶜ
- Calling its existing `classify` function with the actual Codex approval record returns `(None, None)`: it recognizes neither the human words nor an error. The actual record uses `response_item` / `payload.message`; the reader expects Claude-shaped user records. This is a direct parser test, not a fabricated approval or a resume retry. Sources: `harvest_his_words.py:raw_message_text/classify`, diagnostic receipt. ˢʳᶜ
- The production reader's hash was unchanged before/after that test. No production tool, setting, hook, ledger row or alternate approval reader was edited. Source: diagnostic receipt and actual scoped actions. ˢʳᶜ

Adding a Codex folder alone therefore does not demonstrate a working repair; this actual record also fails the current parser. Source: direct classification result and default-root source. ˢʳᶜ

The separate Codex review-adaptation record still says NOT READY FOR OTHER REVIEWS and grants this chat no exception or callback. Targeted searches of its current instructions/procedure records found no consent-reader or TRAIN_HARVEST route. This is a bounded route search, not a claim about every possible tool. Source: [owner status](/Users/andre.richardson/Documents/Codex/2026-11-11/codex-review-workflow-adaptation/outputs/REVIEW-ROUTE-STATUS.md), actual targeted searches. ˢʳᶜ

## Recovery boundary

Required capability: validate the already-given exact human answer from its genuine source, preserve the freshness and full-message checks, reject machine/helper text, and record a normal permitted resume. Sources: `train_ledger.py:291–304` (`his_message_gap`), current approval and exact review procedure. ˢʳᶜ

Proposed next work (not implemented): the existing Codex review-route workstream can use this bounded reproduction to establish a permitted native consent path or propose a reader repair. ⁱⁿᶠ Reason: the observed production route lacks this Codex input path, while this chat's permission covers one review rather than changes to shared train tools. Fix: retain this packet for the route owner and require the applicable repair authority/review before changing production behavior.

Do not use the test-only TRAIN_HARVEST override, forge Claude human-origin messages, manually insert a resume, open a new run to escape the stopped one, or request duplicate consent. No such action was taken. The actual approval remains recorded; T26 now waits on the tool dependency. Sources: production resume guard, exact one-review scope and current records. ˢʳᶜ

This real failure is retained in the two-host blueprint as F19. The accepted requirement includes both Claude and Codex; this attempted Codex approval path fails before review. Sources: [both-host requirement](DECISIONS.md#u894), actual refusal, diagnostic receipt and TODO F19. ˢʳᶜ

Author preflight omission: authentication and Workflow availability were tested, but the later resume’s ability to collect a Codex human approval was not demonstrated before asking for that approval. This omission is retained; the existing Yes remains valid. Fix: establish the genuine consent-input path before another resume-readiness claim. Sources: [initialization probe](../work/native-review-initialization-probe.json), [prepared preflight](../work/review-resume-preflight.json), actual resume refusal. ˢʳᶜ
