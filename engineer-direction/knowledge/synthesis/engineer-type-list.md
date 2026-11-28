---
title: "Engineer type list for the map"
type: synthesis
created: 2026-11-03
updated: 2026-11-03
status: draft
author: llm
tags: [task-04, type-list, engineer-type-map]
---

# Engineer type list (Task 4)

**Type count: 32. Batch count: 7** (32 ÷ 5 = 6.4, rounded up). Batches in list order: types 1 to 5, 6 to 10, 11 to 15, 16 to 20, 21 to 25, 26 to 30, 31 to 32.

Update: the technical-sources file grew from 11 to 26 families after the first version of this list. Families 12 to 26 are handled below: 14 added as types 18 to 31, 1 (family 16) folded into type 14. The independent check (`checks/engineer-type-map-task-04-check.md`) failed the first version; this version applies its fixes.

**missing (internal): 0** (my script over 68 O*NET rows, 26 families and 3 paths; this is not the stop-criterion result, which is the second agent's independent "missing: N"). Every one of the 68 rows in `onet-occupations-checked.md`, all 26 families in `technical-role-families.md` and all 3 paths in `senior-hands-on-paths.md` appears below as a type, as folded, as a step-up path, or as left out. Script check is described at the end.

Sources merged (all read in full this task ˢʳᶜ):
- `knowledge/sources/onet-occupations-checked.md`, cited as "O*NET row N" (its own row numbers 1 to 68).
- `knowledge/sources/technical-role-families.md`, cited as "family N" (its own numbers 1 to 26; each family has 2 or 3 source pages).
- `knowledge/sources/senior-hands-on-paths.md`, cited by path name (Tech lead, Architect, Staff engineer).

Every type name, description and slug is my working choice ⁱⁿᶠ until Jackson reads it at Review point 1. The descriptions are my plain-words rewrite of the source rows, which carry the original wording and links. Scope used: no people-manager roles, military aircraft and defense systems out (the aerospace rows are listed for Jackson to decide), hardware-side roles in. Only the work itself is described; nothing about job demand or earnings was read or recorded.

## The types

| # | Name (plain words) | Slug | What the work is (one sentence) | Source rows |
|---|---|---|---|---|
| 1 | Computer and information research scientist | `computer-research-scientist` | Does research to invent or improve computer hardware and software by building math models (equation-based descriptions of a problem) and new technology. | O*NET row 1 (15-1221.00); the row text does not mention AI, so whether this counts as AI work is Jackson's call |
| 2 | Machine learning and data scientist | `machine-learning-data-scientist` | Turns large piles of data into useful answers using statistics, machine learning (software that learns patterns from examples) and language processing, then tests the models and reports what they show. | O*NET row 2 (listed); rows 24 and 25 folded in |
| 3 | Software engineer | `software-engineer` | Designs, builds, tests and fixes software based on what users need. | O*NET row 3 (listed); rows 17 and 20 folded in |
| 4 | Software tester | `software-tester` | Writes and runs tests to find where software goes wrong, records the bugs and tells the developers. | O*NET row 4 |
| 5 | Systems architect | `systems-architect` | Designs whole computer systems, checks which parts fit together, and watches the running system for problems. | O*NET row 5 (15-1299.08); the Architect path (see step-up paths below) |
| 6 | AI hardware engineer | `ai-hardware-engineer` | Designs, builds and tests chips and computer equipment, including custom chips that run neural networks fast (such as Google's TPU, a chip built for one job), and programs GPUs (graphics processing units, chips that run many calculations at once) with tools such as NVIDIA's CUDA. | O*NET row 6 (listed); rows 8 and 9 folded in; family 8 (both source pages) |
| 7 | Robotics engineer | `robotics-engineer` | Designs, builds and tests robots, reads sensor data, and writes the robot software that runs as cooperating pieces on ROS 2 (the Robot Operating System 2, a framework for robot software). | O*NET row 7 (listed); row 14 folded in; family 10 |
| 8 | Embedded machine learning engineer | `embedded-machine-learning-engineer` | Shrinks a trained model and runs it on a microcontroller (a tiny computer with only kilobytes of memory) by converting it into a C byte array and running it with a small C++ library. | Family 9 |
| 9 | AI security engineer | `ai-security-engineer` | Defends AI systems against deliberate attacks (for example prompt injection: hidden text that hijacks the model's instructions) and tests systems for weak spots. | Family 7 (both source pages); O*NET rows 11, 12 and 21 folded in |
| 10 | AI evaluation engineer | `ai-evaluation-engineer` | Writes tests for AI systems: defines what "good" means with numbers, builds many test cases, and grades the model's answers by exact match, similarity score, or a second model acting as grader. | Family 1 (both source pages) |
| 11 | AI risk and safety engineer | `ai-risk-and-safety-engineer` | Identifies, measures and manages the ways an AI system can cause harm, such as cheating its reward signal or breaking when real-world data differs from training data, using a standard risk framework. | Family 2 (both source pages) |
| 12 | Model training engineer | `model-training-engineer` | Teaches a model from data: picks the loss function (a score for how wrong the model is) and optimizer (the rule that nudges the model to be less wrong), runs the training loop, and checks results on held-out data. | Family 3 (three source pages; the textbook row is contents-page only) |
| 13 | AI serving engineer | `ai-serving-engineer` | Runs trained models for many users at once by batching requests and managing GPU memory, so answers stay fast while more requests are handled per second. | Family 4 (both source pages) |
| 14 | AI data pipeline engineer | `ai-data-pipeline-engineer` | Builds the chain of steps that moves and prepares data for AI, schedules it, and checks the data for missing values, drift (data changing over time) and mismatch between training and live data; also plans how company data stores and warehouses are built. | Family 5 (three source pages; the Sculley row is context only); family 16 folded in; O*NET rows 16 and 48 folded in |
| 15 | AI agent and tooling engineer | `ai-agent-engineer` | Builds AI agents, which are language models that use tools in a loop, chooses how calls are chained or checked by another model, writes tool descriptions the model uses correctly, and tests in a sandbox. | Family 6 (both source pages) |
| 16 | Self-driving car machine learning engineer | `autonomous-driving-ml-engineer` | Trains a neural network that turns camera images straight into steering commands, as one part of a vehicle, running on car hardware. | Family 11, first role |
| 17 | Medical-device AI software engineer | `ai-medical-device-software-engineer` | Develops and checks AI inside regulated medical devices through release, monitoring and updates, including a written change plan filed in advance. Thin basis: the only source is a regulator overview page, not a description of daily work. | Family 11, second role |
| 18 | Retrieval engineer for language-model apps | `ai-retrieval-engineer` | Connects a language model to outside documents: a retrieval step (a search) fetches relevant passages, found by meaning rather than exact words, and the model writes its answer using them; tunes how documents are split, ranked and how often the search misses. | Family 12 (both source pages) |
| 19 | Natural language processing engineer | `natural-language-processing-engineer` | Builds systems that read and produce human language, such as translation and question answering, by pre-training a language model on plain text and fine-tuning it (adjusting it a little with labeled examples) for a task. | Family 13 (both source pages; abstracts only) |
| 20 | Computer vision engineer | `computer-vision-engineer` | Builds networks that recognise what is in images and find and box objects in them. | Family 14 (both source pages; abstracts only) |
| 21 | Model optimization engineer | `model-optimization-engineer` | Shrinks and speeds up trained models for fast, low-power chips: quantization (storing numbers as small integers instead of decimals) and compilers (programs that turn a model into fast machine code). | Family 15 (both source pages; abstracts only) |
| 22 | Interpretability engineer | `interpretability-engineer` | Works out what happens inside a model and tests whether an explanation of its answers is any good, for example by finding internal features that each mean one thing. | Family 17 (both source pages; abstracts only) |
| 23 | AI chip verification engineer | `ai-chip-verification-engineer` | Puts neural networks onto FPGAs (chips you can reprogram after they are made) and tests chip designs before they are built, using Python tests run in a hardware simulator. | Family 18 (second source is the docs front page only) |
| 24 | AI coding tools engineer | `ai-coding-tools-engineer` | Builds and measures AI that edits and writes software, checking its work against real software problems and automatic unit tests (small checks that pass or fail). | Family 19 (both source pages; abstracts only) |
| 25 | Bioinformatics machine learning engineer | `bioinformatics-ml-engineer` | Builds neural networks that predict a protein's 3D shape from its sequence, and works with biological data in code. | Family 20 (second source is contents page only); O*NET rows 26 and 27 stay left out |
| 26 | Remote sensing machine learning engineer | `remote-sensing-ml-engineer` | Applies deep learning to images from satellites and aircraft, and runs analysis on satellite data at large scale. | Family 21 (first source abstract only; second source overview page only) |
| 27 | Speech recognition engineer | `speech-recognition-engineer` | Builds systems that turn spoken audio into text, trained on large amounts of audio, and measures them by word error rate (the share of words wrong). | Family 22 (both source pages; abstracts only) |
| 28 | Recommender-systems engineer | `recommender-systems-engineer` | Builds the system that picks what to show each user: one model narrows a huge catalogue to a short list, and a second model puts that list in order. | Family 23 (both source pages; abstracts only) |
| 29 | Reinforcement learning engineer | `reinforcement-learning-engineer` | Trains a program to act by trial and reward (reinforcement learning): it learns which action earns the most reward over time, tested on games and simulated robot walking. | Family 24 (both source pages; abstracts only) |
| 30 | Federated and privacy-preserving learning engineer | `federated-learning-engineer` | Trains one shared model while the data stays on people's own devices: each device computes an update and a server averages them. | Family 25 (both source pages; abstracts only) |
| 31 | MLOps engineer (machine learning operations) | `mlops-engineer` | Automates the path from experiment to running service by building chains of automatic steps for data preparation, training, checking, serving and monitoring. The sources describe this as a workflow done by data scientists, machine learning engineers and operations teams; they do not present it as a named job with a list of daily duties. | Family 26 (Google Cloud page read in full; second source abstract only) |
| 32 | Aerospace engineer | `aerospace-engineer` | Designs, builds and tests aircraft and spacecraft. Direct military operations are out of scope; the occupation itself is kept (his decision). | O*NET row 30 (17-2011.00); added at Review point 1 by his decision |

Notes on merges (each is a choice Jackson can reverse):
- Type 6 merges O*NET row 6 (hardware design) with family 8 (chip design plus GPU programming). Reason: both describe building the machine that runs AI; family 8's own source is both a chip paper and a GPU programming guide. Possible split in "For Jackson to decide".
- Type 7 merges O*NET row 7 with family 10. Reason: same work, one official definition and one technical source.
- Type 14 absorbs the database rows (16, 48). Reason: the source file itself marks them "folded into data engineer" and family 5 is that work.
- Family 16 (data labeling and data quality: finding wrong labels, creating labels by rules) is folded into type 14 `ai-data-pipeline-engineer`, which already checks training data for missing values and drift. Reason: both work on the quality of data before training. Possible split in "For Jackson to decide".
- Types 19 and 20 overlap with type 12 (training); kept apart because each source describes a separate kind of data (language, images).
- Type 31 (MLOps) is its own type because family 26 gathers the pipeline work as one workflow, but its sources do not name it as one job; it overlaps types 12, 13 and 14. Possible fold in "For Jackson to decide".
- Types 27 to 30 each rest on separate kinds of data or setup (audio, user clicks, reward, data kept on devices); none is described in the first 26 types.
- Type 24 sits next to type 10 (AI evaluation): type 24 measures AI that writes code, type 10 measures AI answers in general.
- Types 2 and 12 overlap (both use machine learning); kept apart because O*NET row 2 is about answering questions from data and family 3 is about training the model itself.

## Senior hands-on paths

I call these "step-up paths" of listed types, not types of their own. Reason for all three: the sources describe how a person works at a higher level (who they influence, how far ahead they plan), not a different technology or a different kind of AI work. A rating of AI work, hardware or software would come out the same as the type they step up from, so a separate type would just repeat that type's rating.

| Path | Decision | Step-up path of | Reason and source |
|---|---|---|---|
| Tech lead | Step-up path | `software-engineer`, and any listed engineering type | Guides how one team builds its product and is usually still an individual contributor; the people side belongs to the manager (out of scope). Source: senior-hands-on-paths.md, Tech lead row (S1, S2). O*NET has no occupation for it (O*NET page note). |
| Architect | Step-up path | `systems-architect`, `software-engineer` | Owns the design of a large, long-lived technical area; the same design work as O*NET row 5, at larger scale. "Software Architect" is a reported job title on O*NET row 3. Source: senior-hands-on-paths.md, Architect row (S3, S4, S4b, S2). |
| Staff engineer | Step-up path | any listed engineering type; O*NET anchor `ai-hardware-engineer` (row 6 lists "Staff Engineer" as a reported title) | Individual contributor above senior engineer who sets technical direction across teams, with no direct reports. Source: senior-hands-on-paths.md, Staff engineer row (S5, S6, S7). |

## Candidate missing families from the Task 3 receipt

Source for the candidate list: `checks/engineer-type-map-task-03-check.md`, Check 5. Rule used: a type is added only if a row already in the source files supports it. Task 3 was re-run for the gaps and added families 12 to 21; those rows are the support below.

| Candidate | Decision | Reason (source rows) |
|---|---|---|
| Machine learning engineer | Covered by `model-training-engineer`, `ai-serving-engineer` and `ai-data-pipeline-engineer` (my ruling, see "For Jackson to decide") | Families 3, 4 and 5 split the work into training, serving and data. No source in the files describes "machine learning engineer" as one job. |
| MLOps (pipelines for training and releasing models) | Added as `mlops-engineer` | Family 26. The Google Cloud page describes the workflow and the people who do it (data scientists, machine learning engineers, operations teams); it does not name a job title or list daily duties. |
| Speech, recommender systems, reinforcement learning, federated learning (found by the independent check) | Added as types 27 to 30 | Families 22 to 25. |
| Machine learning research engineer | Covered by `computer-research-scientist` | O*NET row 1 is the only research definition; "research engineer" is not separated from it. |
| LLM application and retrieval engineer | Added as `ai-retrieval-engineer` (retrieval); language model apps covered by `ai-agent-engineer` | Family 12 supports retrieval; family 6 supports building with language models and tools. |
| Computer vision engineer | Added as `computer-vision-engineer` | Family 14. |
| Natural language processing engineer | Added as `natural-language-processing-engineer` | Family 13. |
| Model optimization | Added as `model-optimization-engineer` | Family 15 (quantization and compilers); also touched by families 4 and 9. |
| AI red-team (staged attacks on AI systems) | Covered by `ai-security-engineer` | O*NET row 12 (Penetration Testers) is folded into it, and family 7 sources catalogue attacks on AI systems. |
| Responsible AI governance and compliance | Covered by `ai-risk-and-safety-engineer` | Family 2's NIST AI risk framework is a governance framework. Regulation-heavy medical case: `ai-medical-device-software-engineer`. |
| Data scientist | Covered by `machine-learning-data-scientist` | O*NET row 2. |
| Data labeling and data quality | Folded into `ai-data-pipeline-engineer` | Family 16 is data work before training; family 5 already checks training data. |
| Interpretability and alignment | Interpretability added as `interpretability-engineer`; alignment problems covered by `ai-risk-and-safety-engineer` | Family 17 for interpretability; family 2 (Amodei et al.) for safety problems. |
| FPGA / accelerator verification | Added as `ai-chip-verification-engineer`; chip design stays in `ai-hardware-engineer` | Family 18. |
| AI-assisted testing and developer tools | Added as `ai-coding-tools-engineer`; plain testing stays in `software-tester` | Family 19 and O*NET row 4. |
| Bioinformatics (flagged in Task 2, O*NET row 26) | Added as `bioinformatics-ml-engineer` | Family 20. |
| Remote sensing (flagged in Task 2, O*NET row 59) | Added as `remote-sensing-ml-engineer` | Family 21. |

## Needs a source (not added)

Nothing from the Task 3 receipt list or the independent check's four missing kinds is left without a source. Items that still need one are in "For Jackson to decide: add as types?" below.

## For Jackson to decide

Every choice below was made by me while building the list. None is settled until you say so.

1. **Aerospace (O*NET rows 30 and 65).** Your words were "military aircraft. Defense systems". O*NET does not separate military from civil work, so leaving the whole occupation out also drops spacecraft, civil flight and avionics (aircraft electronics) work. Left out for now. If you want civil aerospace kept, row 30 becomes a type and row 65 a folded row.
2. **Step-up paths.** Tech lead, Architect and Staff engineer are marked as step-up paths of listed types, not types. If you want them rated on their own, each becomes a type.
3. **Hardware technician rows.** O*NET rows 28, 29, 61, 62, 63, 64 and 68 (robotics, electrical, electromechanical, drafting, calibration, photonics and mechanical technicians) are left out as technician roles under engineers. Hardware-side is in scope, but these are not engineer roles. Say if you want them in.
4. **49 rows left out, many as "not AI work".** Rows 10, 13, 15, 18, 19, 22, 23, 32, 34, 35, 39, 40, 44, 45, 51, 52, 54, 55, 56, 66 and 67 (and others) were left out because the work is not AI. Your gauge rates "AI work" per type as yes, partly or no, and either software or hardware is enough, so these could stay as types and be rated "no" instead of being cut before rating.
5. **Science versus engineering line.** Rows 26, 41, 49 and 59 are left out as "science role, not engineering", yet rows 1 (research scientists) and 2 (data scientists) are listed. Both lines are mine and they do not match. Options: keep rows 1 and 2, or add 26, 41, 49 and 59.
6. **Non-AI rows folded into AI-named types.** Rows 11, 12 and 21 (security) into type 9; rows 24 and 25 (statistics, operations research) into type 2; rows 17 and 20 (programmers, web developers) into type 3. Each fold removes a non-AI occupation from separate rating.
7. **Merges and splits.** Type 6 (chip design plus GPU programming) could be split in two; types 2 and 12 could merge into one "machine learning engineer"; family 16 (data labeling) could be its own type instead of sitting in type 14; types 19 and 20 (language, images) could merge into type 12; type 31 (MLOps) could fold into types 12, 13 and 14 because its sources do not name it as one job.
8. **Family 11 split.** One source family holds two roles (self-driving cars, type 16; medical devices, type 17). I made them two types; they could be one "AI inside a vehicle or device" type.
9. **"Covered by" rulings.** I decided these without a source naming them as one job: machine learning engineer (covered by types 12, 13, 14); machine learning research engineer (type 1); AI red-team (type 9); responsible AI governance (type 11); alignment problems (type 11); data scientist (type 2). Any can become its own type.
10. **Type 1 name.** O*NET row 1's text does not mention AI. I named it "Computer and information research scientist"; whether it counts as AI work is yours to rate.
11. **Thin types.** Type 17 (medical-device AI) rests on one regulator page. Types 19 to 22, 24 to 30 and 31 rest on abstract-only or overview-only pages. Keep them, or hold them until fuller pages are read.
12. **Occupations outside the groups.** The groups were the "related" lists of nine O*NET pages plus the keyword searches. Not made rows: repair trades (49-2094.00, 49-2095.00), Statistical Assistants (43-9111.00), Security Management Specialists (13-1199.07), Energy Engineers (17-2199.03), Wind Energy Engineers (17-2199.10), and six the independent check found: Human Factors Engineers and Ergonomists (17-2112.01), Logistics Engineers (13-1081.01), Agricultural Engineers (17-2021.00), Precision Agriculture Technicians (19-4012.01), Materials Engineers (17-2131.00), Nuclear Engineers (17-2161.00). Say if the groups should widen.

### For Jackson to decide: add as types?

These kinds of work were found by the independent check or earlier, and none has a family with two sources in the sources file, so I have not added them.
- **Large-scale distributed training** (splitting one model across hundreds of GPUs). Candidate source named by the check: Megatron-LM, https://arxiv.org/abs/1909.08053. Could be part of type 12 or its own type.
- **Energy and cost of AI ("Green AI").** Candidate source: https://arxiv.org/abs/1907.10597. Fits your impact gauge.
- **Bias and fairness in AI.** Candidate source: NIST SP 1270. Could sit inside type 11 or be its own type.
- **Neuromorphic hardware** (chips built to work like brain cells). No source yet.
Next action for each, if you say yes: fetch two sources into the families file, then add the type.

## Stop-criterion check: every source row accounted for

Counts: type rows 7 + folded rows 12 + left out rows 49 = 68 O*NET rows; 26 families; 3 paths. missing (internal): 0.

### O*NET rows (68)

| Row | Title | O*NET code | Disposition in this list |
|---|---|---|---|
| 1 | Computer and Information Research Scientists | 15-1221.00 | Listed as type `computer-research-scientist` |
| 2 | Data Scientists | 15-2051.00 | Listed as type `machine-learning-data-scientist` |
| 3 | Software Developers | 15-1252.00 | Listed as type `software-engineer` |
| 4 | Software Quality Assurance Analysts and Testers | 15-1253.00 | Listed as type `software-tester` |
| 5 | Computer Systems Engineers/Architects | 15-1299.08 | Listed as type `systems-architect` |
| 6 | Computer Hardware Engineers | 17-2061.00 | Listed as type `ai-hardware-engineer` |
| 7 | Robotics Engineers | 17-2199.08 | Listed as type `robotics-engineer` |
| 8 | Electrical Engineers | 17-2071.00 | Folded into `ai-hardware-engineer` |
| 9 | Electronics Engineers, Except Computer | 17-2072.00 | Folded into `ai-hardware-engineer` |
| 10 | Blockchain Engineers | 15-1299.07 | Left out: not AI work. |
| 11 | Information Security Engineers | 15-1299.05 | Folded into `ai-security-engineer` |
| 12 | Penetration Testers | 15-1299.04 | Folded into `ai-security-engineer` |
| 13 | Validation Engineers | 17-2112.02 | Left out: factory and process validation, not software or AI. The Task 3 sources contain no link between this work and AI evaluation, so it stays out. |
| 14 | Mechatronics Engineers | 17-2199.05 | Folded into `robotics-engineer` |
| 15 | Microsystems Engineers | 17-2199.06 | Left out: chip fabrication design far from AI work. |
| 16 | Database Architects | 15-1243.00 | Folded into `ai-data-pipeline-engineer` |
| 17 | Computer Programmers | 15-1251.00 | Folded into `software-engineer` |
| 18 | Computer Network Architects | 15-1241.00 | Left out: network design, not AI work. |
| 19 | Computer Systems Analysts | 15-1211.00 | Left out: business-to-IT matching, no AI building. |
| 20 | Web Developers | 15-1254.00 | Folded into `software-engineer` |
| 21 | Information Security Analysts | 15-1212.00 | Folded into `ai-security-engineer` |
| 22 | Digital Forensics Analysts | 15-1299.06 | Left out: investigation and legal evidence work, not AI building. |
| 23 | Business Intelligence Analysts | 15-2051.01 | Left out: reporting work, not engineering. |
| 24 | Statisticians | 15-2041.00 | Folded into `machine-learning-data-scientist` |
| 25 | Operations Research Analysts | 15-2031.00 | Folded into `machine-learning-data-scientist` |
| 26 | Bioinformatics Scientists | 19-1029.01 | Left out: a biology research science role, not an engineering one. The AI-in-this-work part is covered by type `bioinformatics-ml-engineer` (technical family 20). |
| 27 | Bioinformatics Technicians | 15-2099.01 | Left out: support role in biology research. |
| 28 | Robotics Technicians | 17-3024.01 | Left out: hands-on repair and maintenance technician, not an engineer role. |
| 29 | Electrical and Electronic Engineering Technologists and Technicians | 17-3023.00 | Left out: technician role under engineers. |
| 30 | Aerospace Engineers | 17-2011.00 | Left out, pending Jackson (see "For Jackson to decide" item 1): the occupation covers military aircraft and defense systems, his stated scope boundary, but also spacecraft and civil flight work. |
| 31 | Automotive Engineers | 17-2141.02 | Left out as its own type: vehicle engineering. The AI-in-the-vehicle part is covered by type `autonomous-driving-ml-engineer` (technical family 11). |
| 32 | Manufacturing Engineers | 17-2112.03 | Left out: factory process work, not AI. |
| 33 | Web and Digital Interface Designers | 15-1255.00 | Left out: interface design, not AI engineering. |
| 34 | Network and Computer Systems Administrators | 15-1244.00 | Left out: running office IT, not AI work. |
| 35 | Database Administrators | 15-1242.00 | Left out: database upkeep, not AI work. |
| 36 | Computer and Information Systems Managers | 11-3021.00 | Left out: people-manager role (his scope boundary). |
| 37 | Architectural and Engineering Managers | 11-9041.00 | Left out: people-manager role (his scope boundary). |
| 38 | Computer Occupations, All Other | 15-1299.00 | Left out: no description or tasks to judge. Its nine members, per its page, are rows 51 (15-1299.01), 47 (.02), 52 (.03), 12 (.04), 11 (.05), 22 (.06), 10 (.07), 5 (.08) and 53 (.09), all now rows. |
| 39 | Photonics Engineers | 17-2199.07 | Left out: light-based devices, not AI work. |
| 40 | Radio Frequency Identification Device Specialists | 17-2072.01 | Left out: tracking hardware, not AI work. |
| 41 | Mathematicians | 15-2021.00 | Left out: pure and applied math research, not engineering. |
| 42 | Financial Quantitative Analysts | 13-2099.01 | Left out: finance work, not engineering. |
| 43 | Bioengineers and Biomedical Engineers | 17-2031.00 | Left out as its own type: medical-device engineering. The AI-in-the-device part is covered by type `ai-medical-device-software-engineer` (technical family 11). |
| 44 | Solar Energy Systems Engineers | 17-2199.11 | Left out: energy-system design, not AI work. |
| 45 | Nanosystems Engineers | 17-2199.09 | Left out: materials and device research, not AI work. |
| 46 | Engineers, All Other | 17-2199.00 | Left out: no description or tasks to judge. |
| 47 | Geographic Information Systems Technologists and Technicians | 15-1299.02 | Left out: map-data support work, not AI engineering. |
| 48 | Data Warehousing Specialists | 15-1243.01 | Folded into `ai-data-pipeline-engineer` |
| 49 | Biostatisticians | 15-2041.01 | Left out: life-science research statistics, not engineering. |
| 50 | Clinical Data Managers | 15-2051.02 | Left out: health-record data upkeep, not AI engineering. |
| 51 | Web Administrators | 15-1299.01 | Left out: web upkeep, not AI work. |
| 52 | Document Management Specialists | 15-1299.03 | Left out: records handling, not AI work. |
| 53 | Information Technology Project Managers | 15-1299.09 | Left out: project and people-manager role (his scope boundary). |
| 54 | Computer Network Support Specialists | 15-1231.00 | Left out: network support, not AI work. |
| 55 | Computer User Support Specialists | 15-1232.00 | Left out: help-desk work, not engineering. |
| 56 | Telecommunications Engineering Specialists | 15-1241.01 | Left out: communications systems, not AI work. |
| 57 | Health Informatics Specialists | 15-1211.01 | Left out: health IT design, not AI engineering. |
| 58 | Video Game Designers | 15-1255.01 | Left out: game design, not AI engineering. |
| 59 | Remote Sensing Scientists and Technologists | 19-2099.01 | Left out: a science analysis role, not engineering. The AI-in-this-work part is covered by type `remote-sensing-ml-engineer` (technical family 21). |
| 60 | Mathematical Science Occupations, All Other | 15-2099.00 | Left out: no description or tasks to judge. Its one listed member is row 27. |
| 61 | Electro-Mechanical and Mechatronics Technologists and Technicians | 17-3024.00 | Left out: technician role under engineers. |
| 62 | Electrical and Electronics Drafters | 17-3012.00 | Left out: drafting work. |
| 63 | Calibration Technologists and Technicians | 17-3028.00 | Left out: measuring-device technician role. |
| 64 | Photonics Technicians | 17-3029.08 | Left out: technician role, not AI work. |
| 65 | Aerospace Engineering and Operations Technologists and Technicians | 17-3021.00 | Left out, pending Jackson (see "For Jackson to decide" item 1): technician role, and the same aircraft and defense-scope question as row 30. |
| 66 | Mechanical Engineers | 17-2141.00 | Left out: mechanical design, not AI or software work. |
| 67 | Industrial Engineers | 17-2112.00 | Left out: factory systems, not AI work. |
| 68 | Mechanical Engineering Technologists and Technicians | 17-3027.00 | Left out: technician role under engineers. |

### Technical role families (26)

| Family | Name in source | Disposition |
|---|---|---|
| 1 | AI evaluation engineer | Type 10, `ai-evaluation-engineer` |
| 2 | AI risk and safety engineer | Type 11, `ai-risk-and-safety-engineer` |
| 3 | Model training engineer | Type 12, `model-training-engineer` |
| 4 | AI serving engineer | Type 13, `ai-serving-engineer` |
| 5 | Data pipeline engineer for AI | Type 14, `ai-data-pipeline-engineer` |
| 6 | AI agent and tooling engineer | Type 15, `ai-agent-engineer` |
| 7 | AI security engineer | Type 9, `ai-security-engineer` |
| 8 | AI chip and GPU software engineer | Merged into type 6, `ai-hardware-engineer` |
| 9 | Embedded machine-learning engineer | Type 8, `embedded-machine-learning-engineer` |
| 10 | Robotics software engineer | Merged into type 7, `robotics-engineer` |
| 11 | Autonomous-driving machine-learning engineer; AI medical-device software engineer | Types 16 `autonomous-driving-ml-engineer` and 17 `ai-medical-device-software-engineer` (one family, two roles in the source) |
| 12 | Retrieval engineer for language-model apps | Type 18, `ai-retrieval-engineer` |
| 13 | Natural language processing engineer | Type 19, `natural-language-processing-engineer` |
| 14 | Computer vision engineer | Type 20, `computer-vision-engineer` |
| 15 | Model optimization engineer | Type 21, `model-optimization-engineer` |
| 16 | Data labeling and data quality engineer | Folded into type 14, `ai-data-pipeline-engineer` |
| 17 | Interpretability researcher or engineer | Type 22, `interpretability-engineer` |
| 18 | FPGA and AI chip verification engineer | Type 23, `ai-chip-verification-engineer` |
| 19 | AI-assisted testing and developer tools engineer | Type 24, `ai-coding-tools-engineer` |
| 20 | Bioinformatics machine-learning engineer | Type 25, `bioinformatics-ml-engineer` |
| 21 | Remote sensing machine-learning engineer | Type 26, `remote-sensing-ml-engineer` |
| 22 | Speech recognition engineer | Type 27, `speech-recognition-engineer` |
| 23 | Recommender-systems engineer | Type 28, `recommender-systems-engineer` |
| 24 | Reinforcement learning engineer | Type 29, `reinforcement-learning-engineer` |
| 25 | Federated and privacy-preserving learning engineer | Type 30, `federated-learning-engineer` |
| 26 | MLOps engineer | Type 31, `mlops-engineer` |

### Senior hands-on paths (3)

| Path | Disposition |
|---|---|
| Tech lead | Step-up path (see the senior paths table) |
| Architect | Step-up path of `systems-architect` and `software-engineer` |
| Staff engineer | Step-up path of any listed type |

### How the check was run

A script read the 68 row numbers from the O*NET table, the 26 family numbers and the 3 path names, and confirmed each appears in the tables above (68 of 68, 26 of 26, 3 of 3). It does not search for families missing from the three files; that search is the second agent's job (Stop Criterion 4). Anything that agent finds missing is added here and the check re-run.

## Extras: kinds of AI work found but not yet sourced as types (Jackson picks any to add)

The list stops at 31 types by Jackson's decision (2026-11-03, "Stop at 31 + extras list"). Each item below was found by an independent check; a source link is given where the checker opened one. Any he picks gets two sources and becomes a type.

- Generative image model engineer (makes models that create images): https://arxiv.org/abs/2006.11239
- Graph and knowledge-graph engineer (models that work on networks of connected facts): https://arxiv.org/abs/1806.01261 ; https://arxiv.org/abs/2003.02320
- Time-series forecasting and anomaly-detection engineer (predicting values over time, spotting unusual events): https://arxiv.org/abs/1912.09363 ; https://arxiv.org/abs/1901.03407
- Automated machine learning engineer (systems that design models automatically): https://arxiv.org/abs/1808.05377
- Large-scale distributed training engineer (training one model across many machines): Megatron-LM, ZeRO
- Multimodal model engineer (models that handle text and images together): CLIP
- Medical image segmentation engineer (outlining body parts in scans): U-Net
- Green AI (energy and cost of AI)
- Bias and fairness in AI: NIST SP 1270
- Neuromorphic hardware (chips built to work like brain cells): no source yet
- Areas not yet searched by any check: simulation and digital twins; speech synthesis; search and ranking; AI for chip design.

## For Jackson to decide: additions from the final check
- Folds of O*NET rows 8, 9, 14, 16 and 48 (folded into types without being listed as his call).
- Row 53 (IT Project Managers) left out as a people-manager role; it may not be one.
- Rows 38, 46 and 60 left out for "no description".
- Rows 31 and 43 not made their own types.
- Thin types also include 18 and 23.
