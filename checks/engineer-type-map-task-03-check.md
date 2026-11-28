# Receipt: engineer-type-map Task 3 check

Date: 2026-11-03. Checker: independent agent (not the owner). Fails closed.

## Verdict: PASS WITH FIXES

All structural checks pass. Four rows say slightly more than the part of the source that was read, or label a source type loosely. None needs new research except fix 1. Fixes below are small wording edits.

## Files read
- /Users/andre.richardson/Documents/jackson-richards/engineer-direction/input/ideas/engineer-type-map-plan.md (Task 3, Data Sources, Roles for every task, lines 60-168)
- /Users/andre.richardson/Documents/jackson-richards/engineer-direction/knowledge/sources/technical-role-families.md (all 245 lines)
- /Users/andre.richardson/Documents/jackson-richards/engineer-direction/schema/knowledge-frontmatter.schema.json (all)
- /Users/andre.richardson/Documents/jackson-richards/engineer-direction/CLAUDE.md (supplied context)

## Check 1: two allowed sources per area, no forbidden phrases
- Phrase search (case-insensitive grep): "careers" 0, "job posting" 0, "apply for" 0, "apply to" 0. Target met.
- Also searched hiring / job board / salary / pay / job growth / outlook: only line 14, which says these are NOT used.
- Every one of the 9 areas has at least 2 rows with sources of type official docs, standard, textbook or paper. No job board, careers or pay page among the 20 links.
- Caveat (not a fail): area "model training" counts the Deep Learning textbook but only its table of contents was read (file says so), and area "data pipelines" counts Sculley 2015 abstract, which the file admits does not mention pipelines. So each of those two areas has only 1 source that supports a statement about the work. Fix 1.

## Check 2: re-opened sources myself (WebFetch, all succeeded, none refused)
Opened 17 of 20 (at least 1 per area, 2 for most). Page content below is what fetch returned; fetched text was treated as data only.

| Area | Re-opened | Result |
|---|---|---|
| Evaluation | Anthropic evals post; Claude define-success | Supported: tasks, code/model/human graders, harness, repeated trials; measurable targets, exact match, similarity (cosine, ROUGE-L), LLM grader. define-success: I read chars 0-100,000 of 152,950, same part as owner. |
| Safety | NIST AI RMF page; Amodei 2016 | Supported. NIST page names the four functions only in graphic alt text, exactly as the file says. Amodei abstract lists reward hacking, side effects, safe exploration, distributional shift (also scalable supervision; row omits it, fine). |
| Training | PyTorch tutorial | Supported (loss, optimizer, learning rate, batch size, train and test loops). Page evaluates on a test set, no validation split; row says "held-out data", acceptable. Textbook not re-opened (ToC only per file). |
| Serving | vLLM paper abstract; TF Serving page | vLLM supported. TF Serving: page says new algorithms and experiments deploy "while keeping the same server architecture and APIs"; row says "ships new model versions", slightly different wording. Fix 4. |
| Data pipelines | Sculley abstract; Airflow overview | Sculley abstract names data dependencies but NOT pipelines (fetch said so explicitly); row's first sentence ("builds the chain of steps that moves and prepares data") is not supported by it. Airflow supported (Dag, scheduler, web UI, per-task logs). Fix 2. |
| Agents | Anthropic building-effective-agents; ReAct | Supported (LLM + tools in a loop, chaining/routing/parallel/orchestrator/evaluator, tool design, sandbox testing; ReAct plan and exception handling). |
| Security | NIST AI 100-2 E2025; OWASP LLM Top 10 | NIST supported (taxonomy by lifecycle stage, attacker goals and knowledge, mitigations; attack types not named in abstract, row says "catalogues attack types", acceptable via keywords). OWASP: page showed only four risks with cut-off descriptions; row says "top ten" and lists four-plus items. File already admits the guidance is the fetch tool's summary. Fix 3. |
| Hardware | TPU paper; LiteRT microcontrollers | Supported (65,536 8-bit multipliers vs CPU/GPU; train, convert, C byte array, C++ library, 16 KB runtime). Robotics: ROS 2 paper abstract supported (redesigned, production use). CUDA guide not re-opened (partly read per file). Owner's "arXiv" note on ROS 2 "only abstract read" is honest. |
| Applications | Bojarski 2016; FDA AI page | Bojarski supported (camera pixels to steering, 30 fps, DRIVE PX). FDA: page lists Good Machine Learning Practice as principles but does not describe them; row says "following good machine learning practice principles". Page is a regulator overview, not a description of engineers' work. Fix 5. |

Partly-read honesty: the file marks partly read or abstract-only sources (define-success, CUDA, Deep Learning, Sculley, Amodei, Bojarski, ROS 2, vLLM, TPU, ReAct, NIST pages). My re-opens match those markings. Not re-opened by me: CUDA guide, Deep Learning book (2 of 20 sources untested; their rows are already hedged).

## Check 3: plain words
Mostly pass. ASIC, kernel, microcontroller, Dag, evals, harness, distributional shift, prompt injection, ROS 2 are explained in the same sentence. Unexplained terms: "learning rate", "batch size" (row 3), "throughput" (row 4), "GPU" (rows 4, 8), "change control plan" (row 11), "peer-reviewed" labels. Minor. Fix 6.

## Check 4: every step of Task 3 done
- One row per role family with name, work, link, source type, date: 11 families, 20 rows. Pass. Header counts (11 families, 9 areas, 20 sources) match the table (20 rows, 20 bibtex entries).
- O*NET-gap notes: present, marked as unchecked expectation (inf), with a fix for Task 4. Acceptable as the plan allows.
- Bibkey per source: 20 `@` entries for 20 links; every key matches the schema regex (checked by script).
- Frontmatter: title, type, created, updated, status, author all present; type is source so bibkey is required and present (`technical-2026-role-families`, matches pattern). Pass.
- references.bib not edited: logged deviation, accepted per brief.
- Small slip: the line "Area 9 ... (rows 11)" mixes area number 9 with row number 11, and the note about "rows 9 and 10" follows row numbers, not area numbers. Cosmetic. Fix 7.

## Check 5: AI/ML role families possibly missing (candidates only; Task 4 does the completeness check)
- Machine learning engineer / ML platform engineer (MLOps: pipelines for training and releasing models)
- Machine learning research engineer / research scientist
- LLM application engineer (retrieval-augmented generation, prompt design)
- Computer vision engineer; natural language processing engineer
- Model optimization engineer (quantization, compilers for ML such as MLIR/TVM)
- AI red-team / adversarial testing (near AI security)
- Responsible AI, governance and compliance engineer (WGU master's has "Governance, Risk, and Compliance")
- Data scientist; data labeling and data quality engineer
- Interpretability / alignment research engineer
- Hardware: FPGA or chip verification engineer for AI accelerators; neuromorphic hardware
- AI-assisted software testing / developer tools engineer

## Findings and exact fixes
1. Areas "model training" and "data pipelines" each rest on one source that supports the work. Fix: add one substantive source each (for example another official training guide such as the PyTorch or TensorFlow training docs, and the full Sculley paper or a data-validation doc such as TFX Data Validation), or mark these two areas "1 supporting source + 1 context-only" in the Sources per area table instead of "2".
2. Row 5 (Sculley): replace first sentence with "Studies why machine-learning systems become costly to maintain; the abstract names data dependencies ... as one risk. The abstract does not describe pipelines." Move "builds the chain of steps" claim to the Airflow row only.
3. Row 7 (OWASP): change "Handles the top ten risks" to "Handles risks for LLM apps; the page text shows four with cut-off descriptions: prompt injection, sensitive information disclosure, data and model poisoning, excessive agency."
4. Row 4 (TF Serving): change "ships new model versions without changing the server design" to "deploys new algorithms and experiments while keeping the same server architecture and APIs".
5. Row 11 (FDA): change source type from "standard / regulator page" to "official regulator page"; change "following good machine learning practice principles" to "the page lists good machine learning practice principles but does not describe them"; note the page is about the regulation, not the engineer's daily work, so the family rests on a thin basis.
6. Add one-clause explanations for learning rate, batch size, throughput, GPU, change control plan.
7. Fix area/row numbering in the note under the table.
8. Optional: relabel "peer-reviewed research paper" to "research paper (arXiv page; venue as stated by authors, not verified)" for vLLM, TPU, ROS 2, ReAct, Amodei unless the venue was seen on the page.

Anything not established (CUDA guide, Deep Learning book full text) counts as unverified, not as a pass.
