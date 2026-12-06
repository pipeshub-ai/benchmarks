"""How each answer was graded. `chat(messages, max_tokens)` is any call to the grading model
(Gemini 3.8 Flash, temperature 0, in our runs). An answer is fully correct when every key fact is true."""
import json, re


def chat(messages, max_tokens=1024):
    raise NotImplementedError("plug in your model client here")


def grade(q, answer):
    prompt = ("You grade an answer against an answer key from the RISC-V manuals. For each key fact, decide if the answer states it correctly "
              "(same value; wording may differ). An answer that contradicts a fact, or is vague about it, does not state it.\n"
              f"Question: {q['question']}\nKey facts:\n" + "\n".join(f"{i+1}. {f}" for i, f in enumerate(q["key_facts"])) +
              f"\n\nAnswer to grade:\n{answer}\n\nReply with JSON only: {{\"facts\": [true/false per key fact], \"note\": \"<12 words\"}}")
    raw = chat([{"role": "user", "content": prompt}], max_tokens=1024)
    mm = re.search(r"\{.*\}", raw, re.S)
    try: g = json.loads(mm.group(0))
    except Exception: g = {"facts": [], "note": "unparseable grade"}
    n = len(q["key_facts"]); facts = [bool(x) for x in (g.get("facts") or [])][:n]
    return facts + [False] * (n - len(facts)), g.get("note", "")


