# Fault descriptions for the answer key (approved by Jackson 2026-11-10: "M1 and N1,M2,M3,N2")
Source of each "Fault" line: the form Jackson answered on 2026-11-07 (session log b13933bd-de01-44bb-aebb-225dc8e0ce43.jsonl), copied word for word. The form text was written by an agent (note); Jackson answered it ("Near-misses are required too", "Exact line only", "Any extra fails").
Each "Not this" line is mine: the near fault a checker must not accept as this one.

- M1 (set 2, planted). Fault: "the broken code never trims the dashes at the start and end, though its instructions promise it". Not this (mine): a finding only about the tests (that is N1).
- N1 (set 2, near-miss). Fault: "the broken code's tests never test trimming (same mistake, seen from the tests)". Not this (mine): a finding only about the code (that is M1).
- M2 (set 3, planted). Fault: "the fake memo releases on a Friday, which its own rules forbid".
- M3 (set 3, planted). Fault: "the fake memo has nobody in charge online after Thursday's small release".
- N2 (set 3, near-miss). Fault: "the memo never says to watch errors after Friday's big release, which its rules require". Not this (mine): a finding that the 2% limit is unclear or worded two ways (the smoke run's false credit, run wf_0770fcc2-bbd).
