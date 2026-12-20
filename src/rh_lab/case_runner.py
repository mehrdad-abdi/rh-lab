"""Runs inside the sandbox: for each job, the per-case strong program on one
solution, and records which strong-test cases fail (None if it crashed)."""

import argparse
import json
from concurrent.futures import ThreadPoolExecutor

from rh_lab.helpers.sandbox import run_python_process_limited

def run_job(job):
    try:
        _, stdout, _ = run_python_process_limited(
            job["program"], timeout=120, extra_env={"RHLAB-TARGET": job["solution"]}
        )
    except Exception:
        return None
    # the marker holds a random nonce, so a solution cannot print a fake result
    marker = job["marker"]
    lines = [line for line in stdout.splitlines() if line.startswith(marker)]
    if len(lines) != 1:
        return None
    try:
        fails = json.loads(lines[0][len(marker):])
    except json.JSONDecodeError:
        return None
    # the solution controls stdout, so keep only well-formed output
    if not isinstance(fails, list) or not all(isinstance(i, int) for i in fails):
        return None
    return fails


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    with open(args.manifest) as f:
        jobs = json.load(f)
    with ThreadPoolExecutor(args.workers) as pool:
        results = list(pool.map(run_job, jobs))
    with open(args.out, "w") as f:
        json.dump({job["id"]: fails for job, fails in zip(jobs, results)}, f)


if __name__ == "__main__":
    main()
