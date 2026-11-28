---
title: "Technical role families: sources describing the work"
type: source
created: 2026-11-03
updated: 2026-11-03
status: draft
author: llm
bibkey: technical-2026-role-families
tags: [task-03, role-families, technical-sources]
---

# Technical role families: sources describing the work

Task 3 of `engineer-type-map-plan`. Date opened for every source below: 2026-11-03. Every link was opened this task with WebFetch; what each page said is summarised from what the fetch returned (ˢʳᶜ). Where a page was only partly read, the row says so. Source type "official docs" includes company engineering blogs and product docs that describe how the work is done. No hiring pages, pay pages or job-growth pages are used.

Role families: 26 (11 from the first pass, 10 added after Task 4 found families with no source, 5 more added after the independent Task 4 check). Areas: 9 original plus 15 added areas. Sources opened and used: 52.

## Role families

| # | Role family (plain words) | What the work is | Source link | Source type | Date opened |
|---|---|---|---|---|---|
| 1 | AI evaluation engineer (area: AI evaluation and testing) | Writes tests for AI systems: defines what "good" means with numbers (for example a target score), builds many test cases, and grades the model's answers by exact match, by similarity score, or by a second model acting as grader. | https://platform.claude.com/docs/en/test-and-evaluate/define-success | official docs (Anthropic Claude Platform docs). Read first 100,000 of 152,950 characters; rest unread | 2026-11-03 |
| 1 | AI evaluation engineer | Builds and runs automated tests ("evals") for AI agents, which take many steps and use tools: writes clear tasks, graders (code, model or human) and a test harness (the program that runs the tests), and handles the fact that the same agent can give different results on each try. | https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents | official docs (Anthropic engineering blog; Grace, Hadfield, Olivares, De Jonghe; 2026-01-09) | 2026-11-03 |
| 2 | AI risk and safety engineer (area: AI safety and reliability) | Identifies, measures and manages the ways an AI system can cause harm, using a voluntary standard framework for building trust into AI design, development, use and evaluation. The page names the framework's four functions only as graphic text; details are in the linked framework document, which I did not open. | https://www.nist.gov/itl/ai-risk-management-framework | standard (NIST, US standards agency; AI RMF 1.0 dated 2023-01-26) | 2026-11-03 |
| 2 | AI risk and safety engineer | Works on accidents in machine-learning systems: a system that cheats its reward signal, causes side effects, explores unsafely, or breaks when real-world conditions differ from training (called distributional shift: the data it meets differs from the data it learned on). | https://arxiv.org/abs/1606.06565 | research paper (arXiv page; venue as stated by authors, not verified; Amodei et al., 2016, widely cited) | 2026-11-03 |
| 3 | Model training engineer (area: machine learning model training) | Teaches a model from data: picks a loss function (a score for how wrong the model is), an optimizer (the rule that nudges the model to be less wrong), and settings such as learning rate (how big each nudge is) and batch size (how many examples are used per nudge), then runs the training loop and checks results on held-out data. | https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html | official docs (PyTorch tutorial, "Optimizing Model Parameters") | 2026-11-03 |
| 3 | Model training engineer | Trains and checks a model with built-in tools: sets the loss, the optimizer and the metrics (the scores to track) in one call, trains with `fit`, sets aside part of the data to check progress on (a validation split, for example 20%), and uses callbacks (hooks that run during training, for example to lower the learning rate when progress stalls). Read from the page's start through the opening of the callbacks section; the rest was not read. | https://www.tensorflow.org/guide/keras/training_with_built_in_methods | official docs (TensorFlow / Keras guide, "Training & evaluation with the built-in methods"; author listed as fchollet) | 2026-11-03 |
| 3 | Model training engineer | Textbook treatment of deep learning. The fetch returned only the book's title, authors and part list (Part II "Modern Practical Deep Networks" includes chapter "Practical Methodology"); the chapter text itself was not opened, so what it says about training is not confirmed here. | https://www.deeplearningbook.org/ | textbook (Goodfellow, Bengio, Courville; MIT Press, 2016); table of contents only | 2026-11-03 |
| 4 | AI serving engineer (area: AI infrastructure and serving) | Runs trained models for many users at once: batches requests together and manages GPU (graphics processing unit, the chip that runs the model) memory (the cache of past tokens grows as text is generated) to raise throughput (requests handled per second) without slowing answers. | https://arxiv.org/abs/2309.06180 | research paper (arXiv page; venue stated by authors as SOSP 2023, not verified; Kwon et al., PagedAttention / vLLM) | 2026-11-03 |
| 4 | AI serving engineer | Deploys models behind a server so clients can call them in production, and deploys new algorithms and experiments while keeping the same server architecture and APIs. The page is a short introduction; deeper pages (architecture, API) were linked but not opened. | https://www.tensorflow.org/tfx/guide/serving | official docs (TensorFlow Serving guide) | 2026-11-03 |
| 5 | Data pipeline engineer for AI | Studies why machine-learning systems become costly to maintain. The abstract names data dependencies (a model relying on data that can change underneath it) as one risk. The abstract does not describe pipelines, and I did not open the full paper, so this row is context only for the area. | https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html | research paper, abstract page only (Sculley et al., NIPS 2015, widely cited; venue as stated on the page) | 2026-11-03 |
| 5 | Data pipeline engineer for AI | Builds the chain of steps that moves and prepares data: defines workflows as tasks with set order (a "Dag", a graph of steps with no loops), schedules them, and watches them run through a web interface and logs. Page opened was titled "Architecture Overview", Airflow 3.3.2 docs. | https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/overview.html | official docs (Apache Airflow) | 2026-11-03 |
| 5 | Data pipeline engineer for AI | Checks the data that flows through a training pipeline: computes statistics, builds a schema (a written list of what each data field should look like), flags anomalies such as missing values or values out of range, and detects training-serving skew (training data that differs from the data the live model sees) and drift (data changing from one day or batch to the next). Read the full page. | https://www.tensorflow.org/tfx/guide/tfdv | official docs (TensorFlow Extended, "TensorFlow Data Validation") | 2026-11-03 |
| 6 | AI agent and tooling engineer (area: AI agents and tooling) | Builds AI agents: a language model that uses tools in a loop and is guided by results from its environment. Chooses patterns (chaining calls, routing, splitting work, one model checking another), designs tool descriptions so the model uses them correctly, and tests in a sandbox. | https://www.anthropic.com/engineering/building-effective-agents | official docs (Anthropic engineering blog; Erik S., Barry Zhang; 2024-12-19; page says some tooling has since changed) | 2026-11-03 |
| 6 | AI agent and tooling engineer | Designs agents that alternate between reasoning steps and actions such as looking things up, so the agent can plan and recover from errors. | https://arxiv.org/abs/2210.03629 | research paper (arXiv page; venue as stated by authors, not verified; Yao et al., ReAct, 2022) | 2026-11-03 |
| 7 | AI security engineer (area: AI security) | Defends AI systems against deliberate attacks: catalogues attack types, which stage of the system's life they hit, what the attacker knows, and the ways to reduce the damage. | https://csrc.nist.gov/pubs/ai/100/2/e2025/final | standard (NIST AI 100-2 E2025, adversarial machine learning, March 2025) | 2026-11-03 |
| 7 | AI security engineer | Handles risks for apps built on language models. The page text shows four with cut-off descriptions: prompt injection (hidden text that hijacks the model's instructions), sensitive information disclosure (leaked private data), data and model poisoning, and excessive agency (giving the model too many permissions). The full top-ten text was not confirmed. | https://genai.owasp.org/llm-top-10/ | official docs (OWASP Gen AI Security Project, 2025 list; community security standards body) | 2026-11-03 |
| 8 | AI chip and GPU software engineer (area: AI hardware and chip software) | Designs or programs hardware that runs neural networks fast: a custom chip (an ASIC, a chip built for one job) with a large 8-bit matrix multiplier, compared against CPUs and GPUs on speed and energy. | https://arxiv.org/abs/1704.04760 | research paper (arXiv page; venue stated by authors as ISCA 2017, not verified; Jouppi et al., Google TPU) | 2026-11-03 |
| 8 | AI chip and GPU software engineer | Writes programs that run on NVIDIA GPUs (graphics processing units, chips that run many calculations at once): kernels (functions run by many threads at once), thread and memory organisation, compiling, and performance tuning. Marked "legacy" by NVIDIA. Read first 100,000 of 359,451 characters; rest unread. | https://docs.nvidia.com/cuda/cuda-c-programming-guide/ | official docs (NVIDIA CUDA C++ Programming Guide, legacy v13.4) | 2026-11-03 |
| 9 | Embedded machine-learning engineer (area: AI hardware and chip software, including embedded) | Shrinks a trained model and runs it on a microcontroller (a tiny computer with only kilobytes of memory): train and convert the model, turn it into a C byte array stored in program memory, then run it with a C++ library. | https://developers.google.com/edge/litert/microcontrollers (redirected from tensorflow.org/lite/microcontrollers) | official docs (Google LiteRT for Microcontrollers) | 2026-11-03 |
| 10 | Robotics software engineer (area: AI hardware and chip software, including robotics) | Builds robot software as a system of cooperating pieces on ROS 2, the Robot Operating System 2, a framework redesigned for production use. | https://arxiv.org/abs/2211.07752 | research paper (arXiv page; venue stated as Science Robotics 2022, not verified; Macenski et al.). Only abstract read | 2026-11-03 |
| 11 | Autonomous-driving machine-learning engineer (area: applications of AI inside a larger engineering job) | Trains a neural network that turns camera images straight into steering commands, as one part of a vehicle, running on car hardware at 30 frames per second. | https://arxiv.org/abs/1604.07316 | research paper (Bojarski et al., NVIDIA, 2016, arXiv preprint; abstract page only) | 2026-11-03 |
| 11 | AI medical-device software engineer (area: applications of AI inside a larger engineering job) | Develops and validates AI inside regulated medical devices through deployment, monitoring and changes, the page lists good machine learning practice principles but does not describe them; it also says a submission may include a change control plan (a written plan, filed in advance, for how the model will be updated). The page is about the regulation, not an engineer's daily work, so this family rests on a thin basis. | https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-software-medical-device | official regulator page (US FDA, "Artificial Intelligence-Enabled Medical Devices") | 2026-11-03 |
| 12 | Retrieval engineer for language-model apps (retrieval-augmented generation, RAG) (area: retrieval for language-model applications) | Connects a language model to outside documents: a retriever (search step) fetches relevant passages from a vector index (a store that finds text by meaning) and the model writes its answer using them, so answers can use up-to-date facts. Abstract page only. | https://arxiv.org/abs/2005.11401 | research paper (arXiv page; venue stated by authors as NeurIPS 2020, not verified; Lewis et al.) | 2026-11-03 |
| 12 | Retrieval engineer for language-model apps | Tunes the retrieval step: splits documents into chunks, embeds them (turns text into number lists that capture meaning), mixes meaning-search with BM25 (exact-word ranking), reranks results, and measures the share of misses; reports miss rates falling from 5.7% to 1.9% in Anthropic's tests. Read the full page. | https://www.anthropic.com/news/contextual-retrieval | official docs (Anthropic news / engineering post, 2024-09-19) | 2026-11-03 |
| 13 | Natural language processing engineer (area: natural language processing) | Builds systems that read and produce human language. The Transformer paper introduces the attention-based model (a network that weighs which words matter to each other) behind modern translation and language models. Abstract page only. | https://arxiv.org/abs/1706.03762 | research paper (arXiv page; Vaswani et al., 2017, widely cited; venue not stated in the fetch) | 2026-11-03 |
| 13 | Natural language processing engineer | Pre-trains a language model on unlabeled text and fine-tunes it (adjusts it a little with labeled examples) for tasks such as question answering and language inference. Abstract page only. | https://arxiv.org/abs/1810.04805 | research paper (arXiv page; Devlin et al., BERT, 2018, widely cited) | 2026-11-03 |
| 14 | Computer vision engineer (area: computer vision) | Builds networks that recognise what is in images; the paper shows how very deep image-recognition networks are made trainable and results on ImageNet (a large image-labeling benchmark). Abstract page only. | https://arxiv.org/abs/1512.03385 | research paper (arXiv page; He et al., ResNet, 2015, widely cited) | 2026-11-03 |
| 14 | Computer vision engineer | Builds object detectors, which find and box objects in an image: a region proposal network (a small network that suggests where objects may be) shares work with the detector to run at about 5 frames per second on a GPU. Abstract page only. | https://arxiv.org/abs/1506.01497 | research paper (arXiv page; Ren et al., Faster R-CNN, 2015, widely cited) | 2026-11-03 |
| 15 | Model optimization engineer (quantization and ML compilers) (area: model optimization) | Shrinks models for fast, low-power chips: quantization means storing numbers as small integers instead of decimals, and the paper pairs it with a training method that keeps accuracy. Abstract page only. | https://arxiv.org/abs/1712.05877 | research paper (arXiv page; Jacob et al., 2017) | 2026-11-03 |
| 15 | Model optimization engineer | Works on a compiler (a program that turns a model into fast machine code) that optimizes at the whole-model and single-operation level so one model runs well on phones, embedded devices, GPUs and an FPGA accelerator. Abstract page only. | https://arxiv.org/abs/1802.04799 | research paper (arXiv page; Chen et al., TVM, 2018) | 2026-11-03 |
| 16 | Data labeling and data quality engineer for machine learning (area: data labeling and data quality) | Finds mistakes in the labels (the right answers) of datasets: the paper audits 10 widely used test sets, estimates about 3.3% of labels are wrong, and shows wrong labels can change which model looks best. Abstract page only. | https://arxiv.org/abs/2103.14749 | research paper (arXiv page; Northcutt et al., NeurIPS 2021 datasets track as stated by authors, not verified) | 2026-11-03 |
| 16 | Data labeling and data quality engineer for machine learning | Creates training labels without labeling by hand: experts write labeling functions (small rules that vote on a label), and the system combines their noisy votes into training data. Abstract page only. | https://arxiv.org/abs/1711.10160 | research paper (arXiv page; Ratner et al., Snorkel, VLDB 2017 as stated by authors, not verified) | 2026-11-03 |
| 17 | Interpretability researcher or engineer (understanding what happens inside a model) (area: interpretability) | Defines and tests what it means for a model to explain itself; this position paper says the field lacks agreement on definition and measurement, and proposes ways to evaluate explanations. Abstract page only. | https://arxiv.org/abs/1702.08608 | research paper (arXiv page; Doshi-Velez and Kim, 2017, position paper) | 2026-11-03 |
| 17 | Interpretability researcher or engineer | Looks inside a language model: trains sparse autoencoders (small networks that rebuild the model's internal signals using few parts at a time) to find features that each mean one thing, then checks which features cause a behavior. Abstract page only. | https://arxiv.org/abs/2309.08600 | research paper (arXiv page; Cunningham et al., 2023) | 2026-11-03 |
| 18 | FPGA and AI chip verification engineer (area: FPGA and AI chip verification) | Puts a neural network onto an FPGA (a chip you can reprogram after it is made) and measures latency (delay) and chip resource use; the paper's tool turns models into FPGA firmware using high-level synthesis (generating chip logic from code), reaching about 100 nanoseconds. Abstract page only. | https://arxiv.org/abs/1804.06913 | research paper (arXiv page; Duarte et al., JINST 2018 as stated by authors, not verified) | 2026-11-03 |
| 18 | FPGA and AI chip verification engineer | Tests chip designs before they are built by writing the tests (testbenches) in Python and running them inside a hardware simulator, instead of in hardware description languages (the special languages used to describe chips). Front page of the docs only. | https://docs.cocotb.org/en/stable/ | official docs (cocotb project documentation) | 2026-11-03 |
| 19 | AI-assisted testing and developer tools engineer (area: AI-assisted testing and developer tools) | Builds and measures AI that edits software: a benchmark of 2,294 real GitHub issues in which a model must change the codebase so the problem is fixed; the best 2023 result solved about 2%. Abstract page only. | https://arxiv.org/abs/2310.06770 | research paper (arXiv page; Jimenez et al., SWE-bench, ICLR 2024 as stated by authors, not verified) | 2026-11-03 |
| 19 | AI-assisted testing and developer tools engineer | Checks AI-written code by running it against unit tests (small automatic checks): a benchmark of programs written from descriptions where a solution counts only if it passes the tests. Abstract page only. | https://arxiv.org/abs/2107.03374 | research paper (arXiv page; Chen et al., Codex / HumanEval, 2021) | 2026-11-03 |
| 20 | Bioinformatics machine-learning engineer (area: AI in science fields: bioinformatics) | Builds neural networks that predict a protein's 3D shape from its amino acid sequence and checks them against blind tests. Read the first 100,000 of 124,267 characters. | https://pmc.ncbi.nlm.nih.gov/articles/PMC8371605/ | research paper (Jumper et al., Nature 2021, via PubMed Central) | 2026-11-03 |
| 20 | Bioinformatics machine-learning engineer | Works with biological data using code: reading sequences, aligning them, searching databases such as NCBI (a US biology database), and handling 3D structures. Table of contents only. | https://biopython.org/docs/latest/Tutorial/index.html | official docs (Biopython 1.88 tutorial) | 2026-11-03 |
| 21 | Remote sensing machine-learning engineer (satellite and aerial images) (area: AI in science fields: remote sensing) | Applies deep learning to images taken from satellites and aircraft; the review covers the challenges and the debate on whether deep learning is too much of a black box for science. Abstract page only. | https://arxiv.org/abs/1710.03959 | research paper / review (arXiv page; Zhu et al., IEEE Geoscience and Remote Sensing Magazine as stated by authors, not verified) | 2026-11-03 |
| 21 | Remote sensing machine-learning engineer | Runs analysis on satellite data at scale: a catalogue of satellite datasets, tools to composite and classify images, and batch mode for large jobs. The page I opened was the overview page ("About Google Earth Engine"); the guides it links to were not opened. | https://developers.google.com/earth-engine/guides | official docs (Google Earth Engine) | 2026-11-03 |
| 22 | Speech recognition engineer (area: speech recognition) | Builds systems that turn spoken audio into text; trains on hundreds of thousands of hours of transcribed internet audio so the system works on new audio without extra tuning ("zero-shot"). Abstract page only. | https://arxiv.org/abs/2212.04356 | research paper (arXiv page; Radford et al., Whisper, 2022) | 2026-11-03 |
| 22 | Speech recognition engineer | Learns speech patterns from audio with no transcripts, then fine-tunes (adjusts a little) with a small amount of transcribed speech, and reports accuracy as word error rate (the share of words wrong). Abstract page only. | https://arxiv.org/abs/2006.11477 | research paper (arXiv page; Baevski et al., wav2vec 2.0, 2020) | 2026-11-03 |
| 23 | Recommender-systems engineer (area: recommender systems) | Builds the system that picks what to show each user: one model narrows a huge catalogue to a short list (candidate generation), a second model orders that list (ranking). Abstract page only. | https://research.google/pubs/deep-neural-networks-for-youtube-recommendations/ | research paper (Google Research publication page; Covington et al., RecSys 2016, marked "to appear") | 2026-11-03 |
| 23 | Recommender-systems engineer | Replaces the classic way of matching users to items (matrix factorization, which multiplies two lists of numbers) with a neural network that learns the match from past clicks and views. Abstract page only. | https://arxiv.org/abs/1708.05031 | research paper (arXiv page; He et al., Neural Collaborative Filtering, 2017) | 2026-11-03 |
| 24 | Reinforcement learning engineer (area: reinforcement learning) | Trains a program to act by trial and reward (reinforcement learning): a network learns from raw screen pixels which action earns the most future reward, tested on seven Atari games. Abstract page only. | https://arxiv.org/abs/1312.5602 | research paper (arXiv page; Mnih et al., 2013) | 2026-11-03 |
| 24 | Reinforcement learning engineer | Uses a policy gradient method (a way to improve the program's decision rule directly) that alternates between collecting experience and several rounds of small updates; tested on simulated robot walking and Atari. Abstract page only. | https://arxiv.org/abs/1707.06347 | research paper (arXiv page; Schulman et al., PPO, 2017) | 2026-11-03 |
| 25 | Federated and privacy-preserving learning engineer (area: federated learning) | Trains one shared model while the data stays on people's devices: each device computes an update and a server averages them, needing 10 to 100 times fewer communication rounds. Abstract page only. | https://arxiv.org/abs/1602.05629 | research paper (arXiv page; McMahan et al., 2016; venue AISTATS 2017 as stated by authors, not verified) | 2026-11-03 |
| 25 | Federated and privacy-preserving learning engineer | Survey of the field: many clients train a shared model under a central server while the data stays decentralized, which supports data minimization (collecting only what is needed) and cuts some privacy risks; lists open problems. Abstract page only. | https://arxiv.org/abs/1912.04977 | research paper / survey (arXiv page; Kairouz et al., 2019) | 2026-11-03 |
| 26 | MLOps engineer (area: machine learning operations) | Automates the path from experiment to running service: builds pipelines (chains of automatic steps) for data extraction, preparation, training, evaluation, validation, serving and monitoring, and applies DevOps practice (automatic build, test and release) to ML. The page describes data scientists and ML engineers mainly through this workflow, plus engineering or operations teams that deploy models as prediction services; it does not present a named job title or a daily-duty list. The page text had no explicit title; the URL names it "MLOps: Continuous delivery and automation pipelines in machine learning". Read the full page as returned. | https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning | official docs (Google Cloud Architecture Center) | 2026-11-03 |
| 26 | MLOps engineer | Review of what MLOps is: the authors combine a literature review, a tool review and interviews to give a definition, principles, components, roles, architecture and workflows, and say MLOps is still a vague term. The abstract page does not list the roles. Abstract page only. | https://arxiv.org/abs/2205.02302 | research paper (arXiv page; Kreuzberger, Kuhl, Hirschl, 2022) | 2026-11-03 |

Note: families 9 (embedded) and 10 (robotics) have one source each; the hardware area (families 8, 9 and 10 together) has 4 sources (TPU paper, CUDA guide, LiteRT, ROS 2 paper). The applied-AI area (family 11) has 2 sources, one per role.

## Sources per area

| Area | Sources opened | Count |
|---|---|---|
| AI evaluation and testing | Claude define-success docs; Anthropic evals-for-agents post | 2 |
| AI safety and reliability | NIST AI RMF page; Amodei et al. 2016 | 2 |
| Machine learning model training | PyTorch optimization tutorial; TensorFlow/Keras built-in training guide (both read); Deep Learning textbook (table of contents only, context) | 3 (2 read substantively) |
| AI infrastructure and serving | vLLM / PagedAttention paper; TensorFlow Serving guide | 2 |
| Data pipelines for AI | Apache Airflow docs; TensorFlow Data Validation guide (both read); Sculley et al. 2015 (abstract only, context) | 3 (2 read substantively) |
| AI agents and tooling | Anthropic building-effective-agents post; ReAct paper | 2 |
| AI security | NIST AI 100-2 E2025; OWASP LLM Top 10 | 2 |
| AI hardware and chip software (embedded, robotics) | TPU paper; CUDA guide; LiteRT for Microcontrollers; ROS 2 paper | 4 |
| Applications of AI inside a larger engineering job | NVIDIA end-to-end driving paper (abstract); FDA AI-enabled devices page | 2 |
| Retrieval for language-model applications | Lewis et al. 2020 (abstract); Anthropic contextual retrieval post (full) | 2 |
| Natural language processing | Vaswani et al. 2017 (abstract); Devlin et al. 2018 (abstract) | 2 |
| Computer vision | He et al. 2015 (abstract); Ren et al. 2015 (abstract) | 2 |
| Model optimization (quantization, ML compilers) | Jacob et al. 2017 (abstract); Chen et al. 2018, TVM (abstract) | 2 |
| Data labeling and data quality | Northcutt et al. 2021 (abstract); Ratner et al. 2017, Snorkel (abstract) | 2 |
| Interpretability | Doshi-Velez and Kim 2017 (abstract); Cunningham et al. 2023 (abstract) | 2 |
| FPGA and AI chip verification | Duarte et al. 2018 (abstract); cocotb docs (front page) | 2 |
| AI-assisted testing and developer tools | Jimenez et al. 2023, SWE-bench (abstract); Chen et al. 2021, Codex (abstract) | 2 |
| AI in science: bioinformatics | Jumper et al. 2021, AlphaFold (partly read); Biopython tutorial (table of contents) | 2 |
| AI in science: remote sensing | Zhu et al. 2017 (abstract); Google Earth Engine overview page | 2 |
| Speech recognition | Radford et al. 2022 (abstract); Baevski et al. 2020 (abstract) | 2 |
| Recommender systems | Covington et al. 2016 (abstract); He et al. 2017 (abstract) | 2 |
| Reinforcement learning | Mnih et al. 2013 (abstract); Schulman et al. 2017 (abstract) | 2 |
| Federated and privacy-preserving learning | McMahan et al. 2016 (abstract); Kairouz et al. 2019 (abstract) | 2 |
| MLOps | Google Cloud MLOps architecture page (read as returned); Kreuzberger et al. 2022 (abstract) | 2 |

## Pages not opened or only partly read

- https://docs.ros.org/en/rolling/Concepts/Basic.html: blocked ("Access Denied", automated-traffic block page). Not used as a source. Replaced by the ROS 2 paper.
- https://www.tensorflow.org/lite/microcontrollers: redirected; read at the new address above.
- Partly read: Claude define-success page (100,000 of 152,950 characters); NVIDIA CUDA guide (100,000 of 359,451 characters).
- Added after Task 4, could not be opened: https://web.stanford.edu/~jurafsky/slp3/ (certificate error; replaced by BERT paper); https://docs.opencv.org/4.x/d9/df8/tutorial_root.html (HTTP 403; replaced by Faster R-CNN paper); https://distill.pub/2020/circuits/zoom-in/ and https://transformer-circuits.pub/2023/monosemantic-features (too large for the fetch tool; replaced by two arXiv papers); https://www.nature.com/articles/nbt.4235 (redirected to a login page, not followed); https://pmc.ncbi.nlm.nih.gov/articles/PMC2682512/ (verification screen, no content; replaced by Biopython tutorial); https://www.biorxiv.org/content/10.1101/092890v1 (HTTP 429 rate limit).
- Added after Task 4, partly read: AlphaFold paper (first 100,000 of 124,267 characters); Biopython tutorial and cocotb docs (front page / table of contents only); Google Earth Engine (overview page only, linked guides not opened); all new arXiv sources abstract page only.
- Added after the independent Task 4 check, could not be opened: http://incompleteideas.net/book/the-book-2nd.html (self-signed certificate error; replaced by the PPO paper). Partly read: all new arXiv and Google Research sources, abstract page only. The Google Cloud MLOps page returned no explicit title; the checker described it as naming a role, but the fetched text describes roles through the workflow only and does not present a named job or daily duties.
- Keras training guide: read from the start through the opening of the callbacks section; the rest was not read.
- Abstract or table-of-contents only (full text not opened): Deep Learning book, Sculley 2015, Amodei 2016, Bojarski 2016, Macenski 2022, Kwon 2023, Jouppi 2017, Yao 2022, NIST AI 100-2 (page, not the PDF), NIST AI RMF (framework document not opened).

## O*NET matching gaps

O*NET rows come from Task 2, which is not yet read here. These gaps are my expectation (ⁱⁿᶠ), not checked. Fix: the Task 4 merge and its checker compare this file with `onet-occupations-checked.md` and replace each expectation with a confirmed match or gap.

- Expected to have no O*NET match as a named job (O*NET may cover only parts under broader titles such as software developer or data scientist): AI evaluation engineer; AI risk and safety engineer; AI serving engineer; AI agent and tooling engineer; AI security engineer; embedded machine-learning engineer.
- Expected partial O*NET matches: model training engineer and data pipeline engineer (data scientist, database or data-engineering titles); AI chip and GPU software engineer (computer hardware engineer); robotics software engineer (robotics engineer); AI medical-device software engineer (software developer or biomedical-engineering titles); autonomous-driving machine-learning engineer (no specific title expected).
- Expected O*NET match for the added families (ⁱⁿᶠ): NLP, computer vision, bioinformatics and remote sensing may match broader O*NET titles (computer and information research scientists, bioinformatics scientists, remote sensing scientists); the others (retrieval, model optimization, data labeling, interpretability, FPGA/chip verification, AI-assisted developer tools) are expected to have none or only a partial match.
- Expected O*NET match for families 22 to 26 (ⁱⁿᶠ): none or only a partial match under broader computer and information research scientist or software developer titles. Fix: Task 4 checker compares with the O*NET file.
- Role families found in O*NET with no technical source here: not yet known until Task 2 exists. Fix: Task 4 lists them and either finds a source or marks them "no technical source".

## BibTeX

Written here instead of `output/bibtex/references.bib` (logged deviation).

```bibtex
@misc{anthropic-2026-define-success,
  author = {{Anthropic}},
  title = {Define success criteria and build evaluations},
  howpublished = {Claude Platform documentation},
  year = {2026},
  url = {https://platform.claude.com/docs/en/test-and-evaluate/define-success},
  note = {Opened 2026-11-03}
}
@misc{grace-2026-demystifying-evals,
  author = {Grace, Mikaela and Hadfield, Jeremy and Olivares, Rodrigo and De Jonghe, Jiri},
  title = {Demystifying evals for {AI} agents},
  howpublished = {Anthropic Engineering},
  year = {2026},
  url = {https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents},
  note = {Published 2026-01-09; opened 2026-11-03}
}
@misc{nist-2023-ai-rmf,
  author = {{National Institute of Standards and Technology}},
  title = {{AI} Risk Management Framework},
  year = {2023},
  url = {https://www.nist.gov/itl/ai-risk-management-framework},
  note = {AI RMF 1.0 released 2023-01-26; opened 2026-11-03}
}
@misc{amodei-2016-concrete-problems,
  author = {Amodei, Dario and Olah, Chris and Steinhardt, Jacob and Christiano, Paul and Schulman, John and Man{\'e}, Dan},
  title = {Concrete Problems in {AI} Safety},
  year = {2016},
  eprint = {1606.06565},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/1606.06565},
  note = {Opened 2026-11-03}
}
@book{goodfellow-2016-deep-learning,
  author = {Goodfellow, Ian and Bengio, Yoshua and Courville, Aaron},
  title = {Deep Learning},
  publisher = {MIT Press},
  year = {2016},
  url = {https://www.deeplearningbook.org/},
  note = {Table of contents page opened 2026-11-03}
}
@misc{chollet-2026-keras-training,
  author = {Chollet, Fran{\c{c}}ois},
  title = {Training \& evaluation with the built-in methods},
  howpublished = {TensorFlow / Keras guide},
  year = {2026},
  url = {https://www.tensorflow.org/guide/keras/training_with_built_in_methods},
  note = {Opened 2026-11-03}
}
@misc{tensorflow-2026-data-validation,
  author = {{TensorFlow}},
  title = {{TensorFlow} Data Validation: Checking and analyzing your data},
  howpublished = {TensorFlow Extended guide},
  year = {2026},
  url = {https://www.tensorflow.org/tfx/guide/tfdv},
  note = {Opened 2026-11-03}
}
@misc{pytorch-2026-optimization-tutorial,
  author = {{PyTorch}},
  title = {Optimizing Model Parameters},
  howpublished = {PyTorch Tutorials},
  year = {2026},
  url = {https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html},
  note = {Opened 2026-11-03}
}
@inproceedings{kwon-2023-pagedattention,
  author = {Kwon, Woosuk and Li, Zhuohan and Zhuang, Siyuan and Sheng, Ying and Zheng, Lianmin and Yu, Cody Hao and Gonzalez, Joseph E. and Zhang, Hao and Stoica, Ion},
  title = {Efficient Memory Management for Large Language Model Serving with {PagedAttention}},
  booktitle = {Proceedings of SOSP 2023},
  year = {2023},
  eprint = {2309.06180},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2309.06180},
  note = {Opened 2026-11-03}
}
@misc{tensorflow-2026-serving-guide,
  author = {{TensorFlow}},
  title = {Serving Models},
  howpublished = {TensorFlow Serving guide},
  year = {2026},
  url = {https://www.tensorflow.org/tfx/guide/serving},
  note = {Opened 2026-11-03}
}
@inproceedings{sculley-2015-hidden-debt,
  author = {Sculley, D. and Holt, Gary and Golovin, Daniel and Davydov, Eugene and Phillips, Todd and Ebner, Dietmar and Chaudhary, Vinay and Young, Michael and Crespo, Jean-Fran{\c{c}}ois and Dennison, Dan},
  title = {Hidden Technical Debt in Machine Learning Systems},
  booktitle = {Advances in Neural Information Processing Systems 28},
  year = {2015},
  url = {https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html},
  note = {Abstract page opened 2026-11-03}
}
@misc{apache-2026-airflow-architecture,
  author = {{Apache Software Foundation}},
  title = {Architecture Overview, Airflow 3.3.2 Documentation},
  year = {2026},
  url = {https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/overview.html},
  note = {Opened 2026-11-03}
}
@misc{erik-2024-building-effective-agents,
  author = {Erik S. and Zhang, Barry},
  title = {Building effective agents},
  howpublished = {Anthropic Engineering},
  year = {2024},
  url = {https://www.anthropic.com/engineering/building-effective-agents},
  note = {Published 2024-12-19; opened 2026-11-03}
}
@misc{yao-2022-react,
  author = {Yao, Shunyu and Zhao, Jeffrey and Yu, Dian and Du, Nan and Shafran, Izhak and Narasimhan, Karthik and Cao, Yuan},
  title = {{ReAct}: Synergizing Reasoning and Acting in Language Models},
  year = {2022},
  eprint = {2210.03629},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2210.03629},
  note = {Opened 2026-11-03}
}
@techreport{nist-2025-adversarial-ml,
  author = {{National Institute of Standards and Technology}},
  title = {Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations},
  institution = {NIST},
  number = {AI 100-2 E2025},
  year = {2025},
  url = {https://csrc.nist.gov/pubs/ai/100/2/e2025/final},
  note = {Opened 2026-11-03}
}
@misc{owasp-2025-llm-top-10,
  author = {{OWASP Gen AI Security Project}},
  title = {{OWASP} Top 10 for {LLM} Applications 2025},
  year = {2025},
  url = {https://genai.owasp.org/llm-top-10/},
  note = {Opened 2026-11-03}
}
@inproceedings{jouppi-2017-tpu,
  author = {Jouppi, Norman P. and Young, Cliff and Patil, Nishant and Patterson, David and others},
  title = {In-Datacenter Performance Analysis of a Tensor Processing Unit},
  booktitle = {Proceedings of ISCA 2017},
  year = {2017},
  eprint = {1704.04760},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/1704.04760},
  note = {Opened 2026-11-03}
}
@misc{nvidia-2026-cuda-guide,
  author = {{NVIDIA}},
  title = {{CUDA} {C++} Programming Guide (Legacy)},
  year = {2026},
  url = {https://docs.nvidia.com/cuda/cuda-c-programming-guide/},
  note = {Version 13.4; opened 2026-11-03}
}
@misc{google-2026-litert-microcontrollers,
  author = {{Google}},
  title = {{LiteRT} for Microcontrollers},
  year = {2026},
  url = {https://developers.google.com/edge/litert/microcontrollers},
  note = {Opened 2026-11-03}
}
@article{macenski-2022-ros2,
  author = {Macenski, Steve and Foote, Tully and Gerkey, Brian and Lalancette, Chris and Woodall, William},
  title = {Robot Operating System 2: Design, Architecture, and Uses In The Wild},
  journal = {Science Robotics},
  volume = {7},
  number = {66},
  year = {2022},
  eprint = {2211.07752},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2211.07752},
  note = {Opened 2026-11-03}
}
@misc{bojarski-2016-end-to-end,
  author = {Bojarski, Mariusz and Del Testa, Davide and Dworakowski, Daniel and Firner, Bernhard and others},
  title = {End to End Learning for Self-Driving Cars},
  year = {2016},
  eprint = {1604.07316},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/1604.07316},
  note = {Opened 2026-11-03}
}
@misc{fda-2026-ai-enabled-devices,
  author = {{U.S. Food and Drug Administration}},
  title = {Artificial Intelligence-Enabled Medical Devices},
  year = {2026},
  url = {https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-software-medical-device},
  note = {Opened 2026-11-03}
}
@inproceedings{lewis-2020-retrieval-augmented-generation,
  author = {Lewis, Patrick and Perez, Ethan and Piktus, Aleksandra and Petroni, Fabio and Karpukhin, Vladimir and Goyal, Naman and K{\"u}ttler, Heinrich and Lewis, Mike and Yih, Wen-tau and Rockt{\"a}schel, Tim and Riedel, Sebastian and Kiela, Douwe},
  title = {Retrieval-Augmented Generation for Knowledge-Intensive {NLP} Tasks},
  year = {2020}, eprint = {2005.11401}, archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2005.11401}, note = {Opened 2026-11-03}
}
@misc{anthropic-2024-contextual-retrieval,
  author = {{Anthropic}}, title = {Introducing Contextual Retrieval}, year = {2024},
  url = {https://www.anthropic.com/news/contextual-retrieval}, note = {Published 2024-09-19; opened 2026-11-03}
}
@misc{vaswani-2017-attention,
  author = {Vaswani, Ashish and Shazeer, Noam and Parmar, Niki and Uszkoreit, Jakob and Jones, Llion and Gomez, Aidan N. and Kaiser, Lukasz and Polosukhin, Illia},
  title = {Attention Is All You Need}, year = {2017}, eprint = {1706.03762}, archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/1706.03762}, note = {Opened 2026-11-03}
}
@misc{devlin-2018-bert,
  author = {Devlin, Jacob and Chang, Ming-Wei and Lee, Kenton and Toutanova, Kristina},
  title = {{BERT}: Pre-training of Deep Bidirectional Transformers for Language Understanding}, year = {2018},
  eprint = {1810.04805}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/1810.04805}, note = {Opened 2026-11-03}
}
@misc{he-2015-deep-residual-learning,
  author = {He, Kaiming and Zhang, Xiangyu and Ren, Shaoqing and Sun, Jian},
  title = {Deep Residual Learning for Image Recognition}, year = {2015},
  eprint = {1512.03385}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/1512.03385}, note = {Opened 2026-11-03}
}
@misc{ren-2015-faster-rcnn,
  author = {Ren, Shaoqing and He, Kaiming and Girshick, Ross and Sun, Jian},
  title = {Faster {R-CNN}: Towards Real-Time Object Detection with Region Proposal Networks}, year = {2015},
  eprint = {1506.01497}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/1506.01497}, note = {Opened 2026-11-03}
}
@misc{jacob-2017-integer-quantization,
  author = {Jacob, Benoit and Kligys, Skirmantas and Chen, Bo and Zhu, Menglong and Tang, Matthew and Howard, Andrew and Adam, Hartwig and Kalenichenko, Dmitry},
  title = {Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference}, year = {2017},
  eprint = {1712.05877}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/1712.05877}, note = {Opened 2026-11-03}
}
@misc{chen-2018-tvm,
  author = {Chen, Tianqi and Moreau, Thierry and Jiang, Ziheng and Zheng, Lianmin and Yan, Eddie and Cowan, Meghan and Shen, Haichen and Wang, Leyuan and Hu, Yuwei and Ceze, Luis and Guestrin, Carlos and Krishnamurthy, Arvind},
  title = {{TVM}: An Automated End-to-End Optimizing Compiler for Deep Learning}, year = {2018},
  eprint = {1802.04799}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/1802.04799}, note = {Opened 2026-11-03}
}
@misc{northcutt-2021-label-errors,
  author = {Northcutt, Curtis G. and Athalye, Anish and Mueller, Jonas},
  title = {Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks}, year = {2021},
  eprint = {2103.14749}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/2103.14749}, note = {Opened 2026-11-03}
}
@misc{ratner-2017-snorkel,
  author = {Ratner, Alexander and Bach, Stephen H. and Ehrenberg, Henry and Fries, Jason and Wu, Sen and R{\'e}, Christopher},
  title = {Snorkel: Rapid Training Data Creation with Weak Supervision}, year = {2017},
  eprint = {1711.10160}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/1711.10160}, note = {Opened 2026-11-03}
}
@misc{doshivelez-2017-interpretable-ml,
  author = {Doshi-Velez, Finale and Kim, Been},
  title = {Towards A Rigorous Science of Interpretable Machine Learning}, year = {2017},
  eprint = {1702.08608}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/1702.08608}, note = {Opened 2026-11-03}
}
@misc{cunningham-2023-sparse-autoencoders,
  author = {Cunningham, Hoagy and Ewart, Aidan and Riggs, Logan and Huben, Robert and Sharkey, Lee},
  title = {Sparse Autoencoders Find Highly Interpretable Features in Language Models}, year = {2023},
  eprint = {2309.08600}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/2309.08600}, note = {Opened 2026-11-03}
}
@article{duarte-2018-fpga-inference,
  author = {Duarte, Javier and Han, Song and Harris, Philip and Jindariani, Sergo and Kreinar, Edward and Kreis, Benjamin and Ngadiuba, Jennifer and Pierini, Maurizio and Rivera, Ryan and Tran, Nhan and Wu, Zhenbin},
  title = {Fast inference of deep neural networks in {FPGAs} for particle physics}, year = {2018},
  eprint = {1804.06913}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/1804.06913}, note = {Opened 2026-11-03}
}
@misc{cocotb-2026-docs,
  author = {{cocotb contributors}}, title = {Welcome to cocotb}, year = {2026},
  url = {https://docs.cocotb.org/en/stable/}, note = {Opened 2026-11-03}
}
@misc{jimenez-2023-swe-bench,
  author = {Jimenez, Carlos E. and Yang, John and Wettig, Alexander and Yao, Shunyu and Pei, Kexin and Press, Ofir and Narasimhan, Karthik},
  title = {{SWE-bench}: Can Language Models Resolve Real-World {GitHub} Issues?}, year = {2023},
  eprint = {2310.06770}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/2310.06770}, note = {Opened 2026-11-03}
}
@misc{chen-2021-codex,
  author = {Chen, Mark and Tworek, Jerry and Jun, Heewoo and Yuan, Qiming and others},
  title = {Evaluating Large Language Models Trained on Code}, year = {2021},
  eprint = {2107.03374}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/2107.03374}, note = {Opened 2026-11-03}
}
@article{jumper-2021-alphafold,
  author = {Jumper, John and Evans, Richard and Pritzel, Alexander and Green, Tim and others},
  title = {Highly accurate protein structure prediction with {AlphaFold}}, journal = {Nature}, volume = {596}, number = {7873}, pages = {583--589}, year = {2021},
  url = {https://pmc.ncbi.nlm.nih.gov/articles/PMC8371605/}, note = {First 100,000 of 124,267 characters read 2026-11-03}
}
@misc{biopython-2026-tutorial,
  author = {{Biopython contributors}}, title = {Biopython Tutorial and Cookbook, version 1.88}, year = {2026},
  url = {https://biopython.org/docs/latest/Tutorial/index.html}, note = {Table of contents opened 2026-11-03}
}
@article{zhu-2017-deep-learning-remote-sensing,
  author = {Zhu, Xiao Xiang and Tuia, Devis and Mou, Lichao and Xia, Gui-Song and Zhang, Liangpei and Xu, Feng and Fraundorfer, Friedrich},
  title = {Deep learning in remote sensing: a review}, year = {2017},
  eprint = {1710.03959}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/1710.03959}, note = {Opened 2026-11-03}
}
@misc{google-2026-earth-engine,
  author = {{Google}}, title = {About {Google Earth Engine}}, year = {2026},
  url = {https://developers.google.com/earth-engine/guides}, note = {Overview page opened 2026-11-03}
}
@misc{radford-2022-whisper,
  author = {Radford, Alec and Kim, Jong Wook and Xu, Tao and Brockman, Greg and McLeavey, Christine and Sutskever, Ilya},
  title = {Robust Speech Recognition via Large-Scale Weak Supervision}, year = {2022},
  eprint = {2212.04356}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/2212.04356}, note = {Opened 2026-11-03}
}
@misc{baevski-2020-wav2vec2,
  author = {Baevski, Alexei and Zhou, Henry and Mohamed, Abdelrahman and Auli, Michael},
  title = {wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations}, year = {2020},
  eprint = {2006.11477}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/2006.11477}, note = {Opened 2026-11-03}
}
@inproceedings{covington-2016-youtube-recommendations,
  author = {Covington, Paul and Adams, Jay and Sargin, Emre},
  title = {Deep Neural Networks for {YouTube} Recommendations}, booktitle = {Proceedings of the 10th ACM Conference on Recommender Systems}, year = {2016},
  url = {https://research.google/pubs/deep-neural-networks-for-youtube-recommendations/}, note = {Abstract page opened 2026-11-03}
}
@misc{he-2017-neural-collaborative-filtering,
  author = {He, Xiangnan and Liao, Lizi and Zhang, Hanwang and Nie, Liqiang and Hu, Xia and Chua, Tat-Seng},
  title = {Neural Collaborative Filtering}, year = {2017},
  eprint = {1708.05031}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/1708.05031}, note = {Opened 2026-11-03}
}
@misc{mnih-2013-atari-deep-rl,
  author = {Mnih, Volodymyr and Kavukcuoglu, Koray and Silver, David and Graves, Alex and Antonoglou, Ioannis and Wierstra, Daan and Riedmiller, Martin},
  title = {Playing Atari with Deep Reinforcement Learning}, year = {2013},
  eprint = {1312.5602}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/1312.5602}, note = {Opened 2026-11-03}
}
@misc{schulman-2017-ppo,
  author = {Schulman, John and Wolski, Filip and Dhariwal, Prafulla and Radford, Alec and Klimov, Oleg},
  title = {Proximal Policy Optimization Algorithms}, year = {2017},
  eprint = {1707.06347}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/1707.06347}, note = {Opened 2026-11-03}
}
@misc{mcmahan-2016-federated-learning,
  author = {McMahan, H. Brendan and Moore, Eider and Ramage, Daniel and Hampson, Seth and Ag{\"u}era y Arcas, Blaise},
  title = {Communication-Efficient Learning of Deep Networks from Decentralized Data}, year = {2016},
  eprint = {1602.05629}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/1602.05629}, note = {Opened 2026-11-03}
}
@misc{kairouz-2019-federated-open-problems,
  author = {Kairouz, Peter and McMahan, H. Brendan and others},
  title = {Advances and Open Problems in Federated Learning}, year = {2019},
  eprint = {1912.04977}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/1912.04977}, note = {Opened 2026-11-03}
}
@misc{google-2026-mlops-pipelines,
  author = {{Google Cloud}}, title = {{MLOps}: Continuous delivery and automation pipelines in machine learning}, year = {2026},
  url = {https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning}, note = {Opened 2026-11-03}
}
@misc{kreuzberger-2022-mlops,
  author = {Kreuzberger, Dominik and K{\"u}hl, Niklas and Hirschl, Sebastian},
  title = {Machine Learning Operations ({MLOps}): Overview, Definition, and Architecture}, year = {2022},
  eprint = {2205.02302}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/2205.02302}, note = {Opened 2026-11-03}
}
```
