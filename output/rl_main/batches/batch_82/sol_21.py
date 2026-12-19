from collections import Counter

def is_majority(nums, n, element):
    count = Counter(nums)
    return count[element] > n // 2
