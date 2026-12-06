# PipesHub benchmarks

Open benchmarks we run on PipesHub and on other ways of answering questions from documents. Each folder holds one benchmark: its questions and answer key, every system's answers, the grading prompt and scripts, and the costs, so anyone can check the scoring or rerun it.

| Benchmark | What it tests | Write-up |
|---|---|---|
| [riscv-spec](riscv-spec/) | 60 engineering questions on the two ratified RISC-V Instruction Set Manuals (910 pages): table lookups, bit fields, encodings, rules across both volumes, exact rules and near-twins | [AI search on 910 pages of CPU specs](https://pipeshub.com/blog/riscv-spec-benchmark) |

## Layout

Every benchmark folder follows the same shape:

- `README.md`: what is tested, how each system was set up, results, limits and licence.
- `questions.json`: the questions with their answer key and the source page and quotation for each fact.
- `answers/<system>.json`: each system's answers, citations and grades.
- `grade.py`: the grading prompt.
- Any extra data the write-up relies on (for example `costs.json`, `second-grader.json`).

## About PipesHub

PipesHub is an open-source enterprise search and context layer: https://github.com/pipeshub-ai/pipeshub-ai
