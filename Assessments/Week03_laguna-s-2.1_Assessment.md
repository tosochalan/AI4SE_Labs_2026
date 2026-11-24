# Assessment by laguna-s-2.1

# Week 03 Prompting
- Awarded: 3b out of 5b
- Commentary: Task 1 and Task 2 demonstrate solid work: three prompt frameworks (ICIO, PACT, GKP) were selected and structured into prompts, predictions were stored per framework with measured inference times and accuracy, and a composite metric was proposed, implemented, and compared across prompts. Task 3 builds on this with a novel efficiency-weighted metric. Task 4 is essentially incomplete: its output file contains only a placeholder phrase ("for this task") with no analysis, tables, statistical significance test, or explanation of differences. The included graf.png could not be viewed, so judgment is based on the text, which is empty.

## Task 1
- Awarded: 1b   (max 1b)
- Commentary: The student selected ICIO, PACT, and GKP (avoiding ROSES and zero-shot as required). Each prompt is clearly formulated following the structural conventions of its framework (Instruction/Context/Input/Output; Purpose/Action/Constraints/Tone; Generate Knowledge then Generate SQL). The rationale for each choice and expected outcome is explained. The prompts correctly specify the SQL-to-CSV generation task, reference the input/schema files, and instruct not to read the database. Minor gap: explicit source attribution ("where it was found") is not stated. Overall, this meets the core requirements.

## Task 2
- Awarded: 1b   (max 1b)
- Commentary: Predictions were stored for each framework (icio.csv, pact.csv, gkp.csv with 155 rows each). Inference times were measured (icio 13m31s, pact 6m13s, gkp 7m30s) and accuracy computed (icio 27.74% / 43 of 155, pact 27.74% / 43 of 155, gkp 16.13% / 25 of 155). The brief report in output.txt compares the frameworks and concludes pact performed best (tied accuracy, lowest time). A visualization (graf.png) is referenced/created but could not be viewed; judgment is based on the text. The evaluation script (evaluate_retrieval_predictions.py) is present and executable. A minor gap: per-framework CSVs lack an explicit metadata column identifying the prompt framework, though this is documented in output.txt.

## Task 3
- Awarded: 1b   (max 1b)
- Commentary: The student proposed a composite metric: 1,000,000 × accuracy / (time × total_generated_SQL_length), arguing it combines correctness, computational efficiency, and query conciseness (shorter queries preferred for simple tasks). The metric is implemented in metricar.py, which reads the per-framework prediction CSVs, computes total query character length, and outputs the composite score. Calculated values: pact 1.74, gkp 1.04, icio 0.79 — yielding the same ranking as Task 2 (pact > gkp > icio). The report compares these values across prompts. The discussion of whether the metric complements or replaces the original accuracy metric is brief but present (it extends, not replaces, accuracy by adding efficiency and conciseness factors).

## Task 4
- Awarded: 0b   (max 2b)
- Commentary: The output.txt file contains only the placeholder text "for this task" with no substantive content. There is no detailed analysis of metric values, no tables, no graphs, no statistical significance test, and no explanation of why differences between prompts exist. A graf.png image exists in the directory but cannot be viewed, and based on the text there is no report to accompany it. This task is not completed.
