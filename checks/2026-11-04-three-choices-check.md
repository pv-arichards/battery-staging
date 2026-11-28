# Check receipt: three-choices.md

Checked 2026-11-04 by an independent checker. File checked: `engineer-direction/output/three-choices.md` (AI engineer, AI ops engineer, MLOps engineer). Nothing else was changed.

## Verdict: PASS WITH FIXES

No fail-closed blocker. Two exact-quote problems, three claims that go beyond the sources, and the entries are about 2x the length of the approved example. Fixes are exact below.

## Check 1. His quotes and marks

Method: script (python, `-I`) pulled every double-quoted string from the file and tested it as an exact substring of ledger-2026-11-02.md + his-answers-extract.csv + his-written-answers.csv (CSV doubled quotes un-doubled).

- 48 quoted strings. Exact matches for every one of his words except the ones below.
- FAIL A. Line 12: `"makes life for people and the earth better" (your words)`. His words (his-written-answers.csv row 10) are "make life for people and the earth better". "makes" is the assistant's wording from the plan, labelled as his. Fix: change to `"make life for people and the earth better"` (his exact words, row 10). The same exact phrase appears correctly on line 24.
- NOTE B. Line 24: `"nothing shady or questionable"` is not in the three named files. It is his verbatim phrase, recorded in `knowledge/_meta/log.md` line 29 (decision 1: "yes but as long as its nothing shady or questionable") and the plan. Not wrong, but the source is outside the three the file set. Fix: quote it as "yes but as long as its nothing shady or questionable" or note that it comes from the decision log.
- Other unmatched strings are the file's own scare quotes or source titles, not quotes of Jackson: "what you said", "builds the models too", "AI ops engineer", "MLOps engineer", "AIOps". Fine.
- Fragments: several quotes are shorter pieces of his longer sentences (for example "less time spent in code review of agent slop", "i like setting up protocols and testing the integrity of code"). Each is an exact substring. The approved example does the same. CLAUDE.md says "never shortened"; if Jackson reads that strictly, these are a risk. Not counted as a fail.
- Marks, each checked row by row against his-answers-extract.csv: PASS. Agent A18 Like; chat bots A23 Like; tools/instructions A22 and P16 Like; retrieval A20 and P20 Like; fine-tuning A5 and P21 Like; more logical A6 Like; experiments A1 Like; scoring tests A28 and P10 Like; checking AI output C1-17 Like; fraud A9 and harmful content A10 Dislike with the note quoted exactly; environment, utilities, social services B1.27, B1.26, B1.19 Like; serving P14 Unsure "idk what this is"; routing A21 Unsure with note, P22 Like; platform A19 Like; P4 Like; guardrails A32 Like; diagnose A29 and C1-16 Like; root-cause A36 Like; faster C1-22 Like; GPU tools A13 Like; live incidents C1-12 Unsure "if i must"; on call C1-01 Unsure with quoted note, A34 Like; own end to end A35 and C1-02 Like; pipelines C1-18 and P26 Like; A53 Like; P6 Like; A24 Like; P5 Like; A52 and P7 Like; A30 Like; C1-06 Unsure no note; C1-09 and C1-10 Unsure "if i must".
- Marks never called "said": PASS. "said" appears once for his words (line 44: "you said this about security", about his written sentence, not a mark). Minor: "wrote" would be consistent.
- Minor omission, line 31/44 (AI ops): the "mixed" picture leaves out two Likes on responding to failures (P25 "Responding quickly when a system fails", A37 "Respond to security incidents"). Fix: add "Like on responding quickly when a system fails (P25)" next to the Unsure on live incidents.

## Check 2. Sources reopened (WebFetch, 2026-11-04) and pay/WGU

Pay: PASS.
- Levels.fyi ML/AI: median $251,000, 25th $170,000, 75th $375,000, 5,841 salaries, updated Nov 3 2026; total comp = base + annualized stock + bonus. Matches the entries. (pay-sources.md shows the older Nov 2 read: 5,839 and $250,888. The entries use the newer live figures, which match the live page. pay-sources.md is stale, not the entries.)
- Levels.fyi DevOps: median $171,350, $125,000 to $229,000, 1,893 salaries, updated Nov 3 2026. Matches.
- BLS (May 2025): data scientists $120,230; computer and information research scientists $140,300; software developers $135,980. Match.

WGU course names: PASS. Every course name in the entries is on the two live WGU pages and in wgu-program-courses.md. The 8 names under AI engineer, and Unix and Linux, AWS Developer, Governance Risk and Compliance, Network and Security - Foundations, Software Design and Quality Assurance, Back-End Programming, Scripting and Programming - Applications, Foundations of Programming (Python), Agile for Software Engineering, Computer Science Project Development with a Team all appear.

What-the-work-is claims, source by source:
- Supported: latent.space (AI engineer productionizes AI APIs and open models; "One can be quite successful in this role without ever training anything"); Anthropic agents article (agents = models using tools in a loop; tool design); Anthropic contextual retrieval and arXiv 2005.11401 (retrieval); PyTorch tutorial (training); Claude define-success and demystifying-evals (tests, "failures become test cases"); Microsoft ("GenAIOps (sometimes called LLMOps)" quote exact); Red Hat differences; IBM (AIOps = AI for IT operations); Google MLOps architecture (pipeline steps, continuous training, schema and value skew); AWS MLOps; TFDV (statistics, schema, missing data, drift); Airflow (workflows); arXiv 2205.02302 ("MLOps is still a vague term").
- FAIL C (not exact quote). Line 5: `Google calls the language-model version "MLOps for generative AI"`. The Google blog says "MLOps for Gen AI" and "GenOps"; its body says it will "adapt and extend MLOps principles". Fix: write `Google calls it "GenOps" and writes about adapting and extending MLOps for "Gen AI"`, or drop the quote marks.
- BEYOND SOURCE D. Line 54 (MLOps): "In the sources, data scientists do the model-building and the MLOps side takes it from there." Google's document does not say MLOps takes over; it describes a handoff problem at level 0 and MLOps as a shared practice of development and operations. AWS lists data scientists, ML engineers, DevOps, operations as working together. Fix: "In the sources, data scientists explore and build models and engineers deploy and run them; MLOps is the shared practice that joins the two."
- BEYOND SOURCE E. Line 16 (AI engineer): "decide what it sees at each step". The cited Anthropic agents article does not describe this (the fetch says it gives no detailed account). Fix: cite a source that covers it (for example Anthropic's context engineering article, opened and read first) or mark the clause "my reading".
- BEYOND SOURCE F. Line 23: Dislike marks on fraud and harmful-content models "sit on one kind of product an AI engineer could be asked to build". latent.space places fraud detection under classic machine learning, not AI engineer. Fix: "my reading: an AI engineer could be asked to build these, though latent.space files fraud detection under classic machine learning."
- LABEL G. Line 18 (AI engineer): training and experiments on model design is presented as a duty. The only AI-engineer source (latent.space) says this role mostly uses models rather than trains them; it is Jackson's "Both" definition that adds it. Line 12 already says the title is loose. Fix: start line 18 with "In your wide reading of the title (my reading of what that adds):".
- LABEL H. Line 30 (AI ops): "the difference is that you run and watch a finished model system, not build the factory line" is a reading, labelled only in the top note. Fix: add "(my reading)" in the entry.
- IMPRECISE I. Line 40 and the arXiv 2309.06180 citation: the abstract speaks of batching requests and key-value cache memory, not GPUs. GPU efficiency comes from Red Hat (vLLM). Fix: cite Red Hat for the GPU clause, or say "memory the model uses while answering".
- Negative claim "No source I opened uses 'AI ops engineer' as a job title": cannot be proven by this check; consistent with what was reopened. Fine as written.

## Check 3. Format against approved example

- Bottom line first (what it is, fit, pay, one thing to weigh): PASS, all three.
- "What you'd do, and why it would be fun" combined list: PASS.
- Details and sources: PASS.
- No codes (A18, C1-12 and so on): PASS, none shown.
- No "unglamorous parts": PASS.
- Plain words, terms explained: PASS for retrieval, fine-tuning, serving, GPU, regression, MLOps. Unexplained: "pipeline" is explained only in context; "continuous training" is explained.
- Short: FAIL. Word counts: AI engineer 858, AI ops 967, MLOps 796; the approved example is 396. Fix: cut each Details block to pay, fit with words/marks/against, and sources; move the part-by-part gauge and long WGU lists into one line each (top 4 course names). Keep every point-against.
- His meanings: AI engineer = "Both" and AI ops engineer = "Running AI systems (also called LLMOps)" used correctly (log lines 53 and 54). The log has no entry for MLOps from him; the entry uses the standard definition (Google, AWS), which is fine.
- AI ops vs MLOps difference stated and sourced: PASS (top note, Microsoft, Google, Red Hat), with the label fix H.

## Check 4. Forbidden content

PASS. Searched "careers", "job posting", "apply for", "apply to", "outlook", "openings", "growth", "hiring", "companies": no hits. One hit on "employer" (line 12, "depends on the employer's version of the job"); this is about how titles vary, not picking an employer, so not a violation. Pay figures only.

## Check 5. Fit words explained, points against named

PASS. "Fit words (strong, partial, poor) are my judgement: your written words first, your marks second" is stated on line 3, and each entry has a "Fit:" bullet with words, marks and "Against". AI engineer against: checking agent output vs "agent slop", desk work vs working with hands. AI ops against: mixed marks on on-call and incidents, "fun but limiting", desk work. MLOps against: desk work, vague title, Unsure marks on teams and stakeholders. Minor: the file never defines what strong, partial and poor mean in one line each. Fix: add "strong = your words and marks both point at the work; partial = your words point at the goal but your marks on the daily work are mixed; poor = your words or marks point away from it."

## Fix list (apply in order)

1. Line 12: "makes life" to "make life" in the quote of his words (FAIL A).
2. Line 5: correct the Google quote (FAIL C).
3. Line 54: rewrite the handoff sentence (D).
4. Lines 16, 23, 18, 30, 40: sourcing or "my reading" labels (E, F, G, H, I).
5. Shorten each entry toward the example's length (Check 3).
6. Add one-line meanings of strong, partial, poor (Check 5).
7. Add P25/A37 Likes to the AI ops "mixed" sentence; optional: source of "nothing shady or questionable".
