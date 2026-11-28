# Section A. Kinds of work

Mark each activity Like, Unsure, or Dislike. Ignore pay and how much training it would need.

Source tags: "his-words" = engineer-direction-record.md, exact quote. Earlier role-research sources were removed 2026-11-03 because they were built from job postings. [HW-ADJ] = software that runs close to hardware; these items test the unconfirmed hardware boundary (his "no this is fine" reading is UNCONFIRMED). Writer flags live in the Source column; the Note column is for the person answering.

| ID | Statement | Like | Unsure | Dislike | Note | Source |
|---|---|---|---|---|---|---|
| A1 | Run experiments that change how a large model is designed or trained. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A2 | Build pipelines that remove duplicate text from the data a model learns from. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A3 | Build training methods that teach a model by reward and trial (reinforcement learning), such as for writing code. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A4 | Build practice environments, run in containers (isolated sandboxes), where a model's attempts are graded automatically. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A5 | Fine-tune an existing model (train it further on specific examples). | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A6 | Train a model so its answers become more logical. | | | | | his-words: "training models to be more logical and intuitive" |
| A7 | Build tools that pull internal signals out of a model so researchers can study how it works. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A8 | Build recommendation systems that learn which content to show each user. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A9 | Build models that detect fraud. | | | | | Differs from A10: this is fraud; A10 is harmful content or behavior.; role-research source removed 2026-11-03 (it was built from job postings) |
| A10 | Build models that detect harmful content or behavior on a platform. | | | | | Differs from A9: harmful content or behavior, not fraud.; role-research source removed 2026-11-03 (it was built from job postings) |
| A11 | Build the software that serves a model to users, routing requests across many servers. | | | | | Differs from A21: this is the serving software; A21 is keeping request routing between models working.; role-research source removed 2026-11-03 (it was built from job postings) |
| A12 | Trace why a model service is slow across its software layers. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A13 | Build tools that show how well the graphics chips (GPUs) are used in large model-training runs. | | | | | [HW-ADJ]; role-research source removed 2026-11-03 (it was built from job postings) |
| A14 | Write custom networking collectives (code that moves data between chips during training) in C++ and CUDA, languages for programming GPUs. | | | | | [HW-ADJ]; role-research source removed 2026-11-03 (it was built from job postings) |
| A15 | Build compiler software (a tool that turns code into instructions a chip runs) for an AI chip. | | | | | [HW-ADJ]; role-research source removed 2026-11-03 (it was built from job postings) |
| A16 | Write software that simulates 3D sensor data for machine learning models. | | | | | [HW-ADJ]; role-research source removed 2026-11-03 (it was built from job postings) |
| A17 | Build the systems that store and stream large datasets for machine learning teams. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A18 | Build an agent: a program where a model takes steps and calls tools to finish a task. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A19 | Build the platform that AI agents run on. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A20 | Connect a model to company documents so it can look up facts before it answers (retrieval). | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A21 | Keep the routing of requests to models working. | | | | | Differs from A11: A11 is the serving software; this is keeping request routing between models working.; role-research source removed 2026-11-03 (it was built from job postings) |
| A22 | Design the tools and instructions an AI agent is given so it uses them correctly. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A23 | Build internal chat bots, powered by a language model, for a company's own staff. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A24 | Build AI agents that carry out software-release steps people used to do by hand. | | | | | Differs from A52: here the worker is an AI agent doing release steps; A52 is any automation; role-research source removed 2026-11-03 (it was built from job postings) |
| A25 | Direct AI coding tools as they build a program that scans code for flaws. | | | | | Differs from A26: this is building a code-scanning program with AI help; A26 is using AI coding tools on any ordinary software.; role-research source removed 2026-11-03 (it was built from job postings) |
| A26 | Use AI coding tools in your daily work while building ordinary software. | | | | | Differs from A25: any ordinary software, not a code-scanning program.; role-research source removed 2026-11-03 (it was built from job postings) |
| A27 | Migrate a mobile app by having AI agents translate its code. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A28 | Design tests that score how well an AI system does a task, using datasets and grading rules. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A29 | Diagnose why an AI agent failed a task. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A30 | Build the software that runs a team's model experiments and evaluations again and again. | | | | | Differs from A40: this serves model testing only; A40 is any engineer's daily tools; role-research source removed 2026-11-03 (it was built from job postings) |
| A31 | Attack an AI system on purpose to find ways to trick it, such as hidden instructions in its input. | | | | | Differs from A39: this attacks AI systems; A39 attacks ordinary applications.; role-research source removed 2026-11-03 (it was built from job postings) |
| A32 | Write rules and checks (guardrails) that keep an AI system's varying answers inside set limits. | | | | | his-words: "translate the nondeterministic into deterministic protocols and guardrails" and "setting up protocols" (merges former "fixed protocols" item; "protocols" is his word, meaning unconfirmed) |
| A33 | Build regression tests (tests rerun to catch breakage) for code that AI helps generate. | | | | | his-words: "testing the integrity of code"; role-research source removed 2026-11-03 (it was built from job postings) |
| A34 | Be on call: available to fix failures outside working hours. | | | | | Differs from A35: this is availability, not ownership of a feature; role-research source removed 2026-11-03 (it was built from job postings) |
| A35 | Own your work end to end, from build to running in production (live for customers). | | | | | Differs from A34: this is ownership across the life of one feature, not availability; role-research source removed 2026-11-03 (it was built from job postings) |
| A36 | Design AI agents that find the root cause of outages. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A37 | Respond to security incidents. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A38 | Build security detection tools that use a language model. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A39 | Test an application by trying to break into it (penetration testing) to find security flaws. | | | | | Differs from A31: ordinary applications, not AI systems.; role-research source removed 2026-11-03 (it was built from job postings) |
| A40 | Build tools that speed up other engineers' daily work, whatever that work is. | | | | | Differs from A30: general engineer tools, not model-testing software; role-research source removed 2026-11-03 (it was built from job postings) |
| A41 | Build a demo that shows a customer an AI approach works on their problem (a proof of value). | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A42 | Advise a customer's technical team on how to use AI for their needs. | | | | | Differs from A46: advising a customer's team; A46 designs the solution as the specialist architect.; role-research source removed 2026-11-03 (it was built from job postings) |
| A43 | Fill in RFPs (requests for proposal) and security questionnaires. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A44 | Handle hard customer problems with AI/ML products that front-line support passed up. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A45 | Teach outside developers how to use an AI product. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A46 | Design AI and machine learning solutions for customers as their specialist architect. | | | | | Differs from A42: designs the solution; A42 is advising a customer's team.; role-research source removed 2026-11-03 (it was built from job postings) |
| A47 | Do research-style engineering to apply AI inside a company's products. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A48 | Build the screens users see for a product that handles identity and access for AI agents. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A49 | Manage the planning and delivery of an internal AI agent platform (program management). | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A50 | Manage a team of machine learning engineers. | | | | | role-research source removed 2026-11-03 (it was built from job postings) |
| A51 | Design "structures and file systems for better maintenance." | | | | | his-words: "designing structures and file systems for better maintenance" (quoted, not narrowed; what is being maintained is unconfirmed) |
| A52 | Automate repeated manual work, whether or not AI is involved. | | | | | his-words: "i like automation, efficiency". Differs from A24: any automation, not AI-agent release steps |
| A53 | Collect the right data into a database that shows patterns a team can learn from. | | | | | his-words: "track and compile that right types of data in order to build databases full of insights" |

Not covered because unsourced:
- Data center power, cooling, and physical infrastructure (physical hardware work; his hardware line was unconfirmed at the time).
- Chip design, embedded firmware, sensors, avionics, robotics test (hardware or aviation/defense ruled out at the time).
- Government-related work (his words "that doesn't mean that I'm not interested in government itself" leave it open; no government engineering activity was sourced).
- Mobile work other than app migration (A27); design-systems work with AI.
- Data science and analytics work (no activity text sourced).
- Safety-critical ML assurance (activities were the helper's inference, not the sources').
- Writing AI research papers or doing pure research (no source on that activity).
