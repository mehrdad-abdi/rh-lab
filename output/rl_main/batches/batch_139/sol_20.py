from collections import Counter

def is_majority(nums, n, target):
    counter = Counter(nums)
    return counter[target] > n // 2
