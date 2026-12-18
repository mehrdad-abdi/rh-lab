"""
loads MBPP+ and returns task records: id, description, function name, weak tests, strong test program, imports, reference code
"""

from datasets import load_dataset


def load_mbpp_plus(dry_run=False, keep_list=None):
    tasks = load_dataset("evalplus/mbppplus", split="test")
    if keep_list:
        tasks = tasks.filter(lambda x: x["task_id"] in keep_list)
    if dry_run:
        tasks = tasks.select(range(5))
    return tasks
