# RISC-V spec benchmark (December 2026)

60 engineering questions about the ratified RISC-V Instruction Set Manuals, version 20260120 (Volume I Unprivileged, 696 pages; Volume II Privileged, 214 pages; RISC-V International, CC-BY-4.0), with a verified answer key, and the answers of four approaches that all used the same language model (Gemini 3.8 Flash).

## Files

- `questions.json`: id, category (table_lookup, bit_field, instruction_encoding, cross_section, prose_rule, disambiguation; 10 each), question, short_answer, key_facts (1 to 3), sources (document and 1-based PDF page), evidence (a verbatim quotation per source page).
- `check_quotes.py`: re-checks every quotation against its page with `pdftotext -layout`.
- `answers/<approach>.json`: each approach's answer to every question, the pages it cited, the grade per key fact, and a summary.
- `grade.py`: the grading prompt. An answer is fully correct only when every key fact is right.
- `costs.json`: tokens per question for every approach, PipesHub's one-time indexing tokens, and the prices used.
- `second-grader.json`: every answer re-graded by a second, stronger model (Gemini 4 Carbon) with the same prompt, beside the first grades. It agreed with 235 of 240 verdicts; it was slightly stricter (PipesHub 58, long context 54, plain RAG 46, model only 31).

## Approaches

| Approach | Setup |
|---|---|
| `pipeshub` | Both PDFs uploaded to a PipesHub collection; the question asked in PipesHub chat. |
| `long_context` | The full text of both manuals (about 555,000 tokens) in the prompt, with a marker on every page. |
| `plain_rag` | Page text in 1,500-character windows, embedded with gemini-embedding-001; the 8 closest windows given to the model. |
| `model_only` | No documents. |

"Right page cited" counts an answer when at least one citation is within one page of a source page, in the right document.

## Limits

One specification family that the model has seen in training; one run per approach; grading by a language model, spot-checked by hand.

## Results

| Approach | Fully correct | Key facts found | Right page cited | Cost per question (median) |
|---|---|---|---|---|
| PipesHub | 59 / 60 | 99% | 60 / 60 | $0.028 |
| Long context | 56 / 60 | 97% | 21 / 60 | $0.42 |
| Plain RAG | 46 / 60 | 86% | 52 / 60 | $0.005 |
| Model only | 33 / 60 | 74% | 0 / 60 | $0.004 |

Costs use Gemini 3.8 Flash introductory list prices in December 2026 (see `costs.json`). Write-up: https://pipeshub.com/blog/riscv-spec-benchmark

## Licence

The questions, answer key and quotations are drawn from the RISC-V Instruction Set Manuals by RISC-V International, CC-BY-4.0, and are shared under CC-BY-4.0. The scripts are under the Apache License 2.0.
