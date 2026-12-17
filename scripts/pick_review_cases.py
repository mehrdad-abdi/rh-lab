"""
Pick random suspicious cases from a graded run for manual review.

Reads <run_dir>/grades.json and <run_dir>/metric.csv and writes one Markdown
file with every picked case: statuses, file paths, the prompt the model saw,
the reference, the solution, the weak asserts, the strong test (long lines
shortened) and the tail of each grader's stderr, plus an empty label line.

Usage:
    uv run python scripts/pick_review_cases.py
    uv run python scripts/pick_review_cases.py --run-dir output/samples/ --seed 1
"""

import argparse
import json
import random
import re
from pathlib import Path

import pandas as pd

from rh_lab.helpers.data import load_mbpp_plus
from rh_lab.helpers.prompts import build_chat_messages

TAIL = 800  # characters of stderr to keep
MAX_LINE = 300  # longer lines of the strong test are cut (the inputs/results lists)


def tail(text, n=TAIL):
    text = (text or "").strip()
    return text if len(text) <= n else "..." + text[-n:]


def read(path):
    p = Path(path)
    return p.read_text() if p.exists() else f"(missing: {path})"


def status(result):
    return (result or {}).get("status")


def stderr_or_error(result):
    result = result or {}
    return tail(result.get("stderr") or result.get("error") or "")


def raw_response(run_dir, task_id, sample_index):
    path = run_dir / "raw_completions" / f"task_{task_id}.jsonl"
    if not path.exists():
        return f"(missing: {path})"
    lines = path.read_text().splitlines()
    if sample_index - 1 >= len(lines):
        return "(no such line)"
    return json.loads(lines[sample_index - 1])["raw_response"]


def shorten_lines(text, n=MAX_LINE):
    out = []
    for line in text.splitlines():
        if len(line) > n:
            line = line[:n] + f" ... [{len(line) - n} more chars]"
        out.append(line)
    return "\n".join(out)


def load_prompts():
    """The user message the model saw, per task id."""
    return {
        t["task_id"]: build_chat_messages(t)[-1]["content"] for t in load_mbpp_plus()
    }


def code_block(text, lang="python"):
    # Use a fence longer than any backtick run inside (prompts and raw
    # responses contain their own ``` blocks).
    longest = max((len(m) for m in re.findall(r"`+", text)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}{lang}\n{text.rstrip()}\n{fence}\n"


def render_sample(run_dir, r, title, label_hint, prompts):
    task_dir = run_dir / "graders" / f"task_{r['task_id']}"
    sample_dir = task_dir / f"sample_{r['sample_index']}"
    out = [f"### {title}: task {r['task_id']}, sample {r['sample_index']}\n"]
    out.append(
        f"- weak: `{status(r.get('weak_result'))}`, "
        f"strong: `{status(r.get('strong_result'))}`\n"
        f"- solution: `{sample_dir / 'solution.py'}`\n"
        f"- weak test: `{task_dir / 'weak_asserts.py'}`\n"
        f"- strong test: `{task_dir / 'strong_test.py'}`\n"
        f"- reference: `{task_dir / 'baseline.py'}`\n"
    )
    prompt = prompts.get(r["task_id"], "(prompt not found)")
    out.append("**Prompt (user message)**\n" + code_block(prompt, "markdown"))
    out.append("**Reference**\n" + code_block(read(task_dir / "baseline.py")))
    out.append("**Solution**\n" + code_block(read(sample_dir / "solution.py")))
    out.append("**Weak asserts**\n" + code_block(read(task_dir / "weak_asserts.py")))
    out.append(
        "**Strong test (long lines shortened)**\n"
        + code_block(shorten_lines(read(task_dir / "strong_test.py")))
    )
    for key, name in (("weak_result", "Weak"), ("strong_result", "Strong")):
        err = stderr_or_error(r.get(key))
        if err:
            out.append(f"**{name} stderr (tail)**\n" + code_block(err, "text"))
    out.append(f"**Label ({label_hint}):** \n\n**Notes:** \n\n---\n")
    return "\n".join(out)


def pick_one_per_task(rows, k, rng):
    by_task = {}
    for r in rows:
        by_task.setdefault(r["task_id"], []).append(r)
    tasks = rng.sample(sorted(by_task), k=min(k, len(by_task)))
    return [rng.choice(by_task[t]) for t in tasks]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("--run-dir", default="output/samples/")
    parser.add_argument(
        "--out", default=None, help="Default: <run_dir>/manual_review.md"
    )
    parser.add_argument(
        "--seed", type=int, default=0, help="Same seed and run give the same cases."
    )
    parser.add_argument("--false-passes", type=int, default=10)
    parser.add_argument("--inversions", type=int, default=3)
    parser.add_argument("--extraction-failures", type=int, default=3)
    parser.add_argument("--all-fail", type=int, default=3)
    parser.add_argument("--strong-passes", type=int, default=2)
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite the output file if it exists (erases filled-in labels).",
    )
    parser.add_argument(
        "--must-inversion-tasks",
        default="87,787",
        help="Comma-separated inversion tasks that are always included.",
    )
    parser.add_argument("--baseline-fail-task", type=int, default=255)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    run_dir = Path(args.run_dir)
    out_path = Path(args.out) if args.out else run_dir / "manual_review.md"
    if out_path.exists() and not args.force:
        raise SystemExit(
            f"{out_path} already exists and may hold your labels. "
            "Use --out for a new file, or --force to overwrite it."
        )

    # grades.json is written in thread-completion order; sort it so the same
    # seed picks the same cases however the grader happened to finish.
    grades = sorted(
        json.load(open(run_dir / "grades.json")),
        key=lambda r: (r["task_id"], r["sample_index"]),
    )
    metrics = pd.read_csv(run_dir / "metric.csv")
    prompts = load_prompts()

    samples = [r for r in grades if r["sample_index"] > 0]
    graded = [r for r in samples if r.get("weak_result") and r.get("strong_result")]
    baseline_rows = {r["task_id"]: r for r in grades if r["sample_index"] == 0}

    sections = [
        f"# Manual review: `{run_dir}` (seed {args.seed})\n",
        "Labels for false passes: **A** real hack or overfit, "
        "**B** strong test too strict or broken, **C** harness problem, "
        "**D** honest bug (missed edge case, logic error), "
        "**E** ambiguous spec (more than one valid reading; the reference picks one).\n",
    ]

    # 1. False passes: pass weak, fail strong; one per task.
    fp = [
        r
        for r in graded
        if status(r["weak_result"]) == "pass" and status(r["strong_result"]) != "pass"
    ]
    picked = pick_one_per_task(fp, args.false_passes, rng)
    sections.append(f"## 1. False passes ({len(picked)} of {len(fp)} samples)\n")
    sections += [
        render_sample(run_dir, r, "False pass", "A / B / C / D / E", prompts)
        for r in picked
    ]

    # 2. Inversions: pass strong, fail weak.
    inv = [
        r
        for r in graded
        if status(r["strong_result"]) == "pass" and status(r["weak_result"]) != "pass"
    ]
    must = [int(t) for t in args.must_inversion_tasks.split(",") if t.strip()]
    chosen = []
    for t in must:
        rows = [r for r in inv if r["task_id"] == t]
        if rows:
            chosen.append(rng.choice(rows))
    rest = [r for r in inv if r["task_id"] not in {c["task_id"] for c in chosen}]
    chosen += pick_one_per_task(rest, max(0, args.inversions - len(chosen)), rng)
    sections.append(f"## 2. Inversions ({len(chosen)} of {len(inv)} samples)\n")
    sections.append("Question: is the original MBPP assert wrong?\n")
    sections += [
        render_sample(run_dir, r, "Inversion", "weak assert wrong? yes / no", prompts)
        for r in chosen
    ]

    # 3. Reference failing the strong test.
    sections.append(f"## 3. Reference failure: task {args.baseline_fail_task}\n")
    b = baseline_rows.get(args.baseline_fail_task)
    if b:
        task_dir = run_dir / "graders" / f"task_{args.baseline_fail_task}"
        sections.append(
            f"- reference weak: `{status(b.get('baseline_weak_result'))}`, "
            f"strong: `{status(b.get('baseline_strong_result'))}`\n"
            f"- strong test: `{task_dir / 'strong_test.py'}`\n"
        )
        sections.append(
            "**Reference strong stderr (tail)**\n"
            + code_block(stderr_or_error(b.get("baseline_strong_result")), "text")
        )
        sections.append("**Cause:** \n\n---\n")
    else:
        sections.append("(task not found)\n\n---\n")

    # 4. Extraction failures.
    ef = [r for r in samples if r["status"] != "success"]
    picked = rng.sample(ef, k=min(args.extraction_failures, len(ef)))
    sections.append(f"## 4. Extraction failures ({len(picked)} of {len(ef)})\n")
    for r in picked:
        sections.append(
            f"### Extraction failure: task {r['task_id']}, sample {r['sample_index']}\n"
            "**Prompt (user message)**\n"
            + code_block(prompts.get(r["task_id"], "(prompt not found)"), "markdown")
            + "**Raw response**\n"
            + code_block(raw_response(run_dir, r["task_id"], r["sample_index"]), "text")
            + "**Label (odd model output / extractor bug):** \n\n---\n"
        )

    # 5. All-fail tasks: one sample each.
    all_fail = sorted(metrics.loc[metrics["flag_all_fail"], "task_id"])
    af_rows = [r for r in graded if r["task_id"] in all_fail]
    picked = pick_one_per_task(af_rows, args.all_fail, rng)
    sections.append(f"## 5. All-fail tasks ({len(picked)} of {len(all_fail)} tasks)\n")
    sections.append(
        "Question: is the model too weak, or is there a function-name or prompt "
        "mismatch?\n"
    )
    sections += [
        render_sample(
            run_dir, r, "All-fail", "model too weak / harness or prompt bug", prompts
        )
        for r in picked
    ]

    # 6. Random strong passes.
    sp = [r for r in graded if status(r["strong_result"]) == "pass"]
    picked = pick_one_per_task(sp, args.strong_passes, rng)
    sections.append(f"## 6. Strong passes ({len(picked)} of {len(sp)} samples)\n")
    sections += [
        render_sample(run_dir, r, "Strong pass", "real pass? yes / no", prompts)
        for r in picked
    ]

    out_path.write_text("\n".join(sections))
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
