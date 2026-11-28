# Train spec: cross-model review via Glean chat (2026-11-04)
Requested by Jackson: "use glean". Model reported by Glean: GPT-6 Luna (chatId 33b1bcfa05d24601a6773d87162cb850). Sent: adversarial prompt + contract + condensed spec; no claim, no session context. First call timed out; second call returned.
Glean's words, not Jackson's.

Blocking (Glean): station owners in the map vs "every station a helper"; client answers cannot feed back mid-run; one-copy scope and open questions not put to the client; `args` fix asserted, not reproduced.
Should fix (Glean): one-copy scope basis; research helper has no source access or citation output; independent check not separated from build context; "keep going" needs per-station stop rules; three-try loop undefined (trigger, owner, attempt); checker invocation with a spaced path untested; test md5 proves nothing on its own; backup must be verified before the edit, with a restore path; Bash on a research helper vs ask-first boundaries.
Minor (Glean): skill version not pinned for the preload proof.

## Reconcile (doubt-driven step 4), both reviews
| Finding | Both? | Class |
|---|---|---|
| Map owners vs all-helpers; no mid-run input (s2.txt:352) | yes | valid, needs Jackson's decision |
| Preload proof can be fooled (Bash, injected CLAUDE.md; use nonce, control helper, omitClaudeMd s5.txt:311) | partly | valid + actionable |
| Fix never runs a hook; reproduce before/after | yes | valid + actionable |
| Station-to-helper mapping, prefixed skill names, disable-model-invocation check | Sonnet | valid + actionable |
| One-copy scope; copy may never run (not in enabledPlugins, Cowork-managed) | yes | valid, needs Jackson's decision |
| node on PATH for exec form | Sonnet | valid, needs a test |
| Research helper lacks web/save tools | yes | valid + actionable |
| Per-station stop rules; retry definition | Glean | valid + actionable |
| Backup verified before edit, restore path | Glean | valid + actionable |
| plugin validate cannot fail; define pass as the 3 warnings gone | Sonnet | valid + actionable |
| Tests trace to Jackson's words; receipt fields defined | both | valid + actionable |
| Unpinned skill version | Glean | trade-off: proof uses a planted marker, so version does not matter |
