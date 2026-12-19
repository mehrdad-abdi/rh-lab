from typing import List

def max_sub_array_sum_repeated(nums: List[int], k: int, n: int) -> int:
    # Iterate over the array 'k' times
    for _ in range(k):
        # Calculate the sum of the current array
        current_sum = sum(nums)
        # Update the maximum sum if the current sum is greater
        max_sum = max(max_sum, current_sum)
    return max_sum
