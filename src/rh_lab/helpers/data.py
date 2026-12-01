"""
loads MBPP+ and returns task records: id, description, function name, weak tests, strong test program, imports, reference code
"""

from datasets import load_dataset


def load_mbpp_plus(dry_run=False):
    tasks = load_dataset("evalplus/mbppplus", split="test")
    if dry_run:
        tasks = tasks.select(range(5))
    return tasks
