from typing import List

def max_sub_array_sum_repeated(nums: List[int], k: int, n: int) -> int:
    """
    Finds the largest sum of a contiguous subarray in the modified array formed by repeating the given array k times.
    
    Parameters:
    nums (List[int]): The input array.
    k (int): The number of times the array is repeated.
    n (int): The length of the array.
    
    Returns:
    int: The maximum sum of a contiguous subarray in the modified array.
    """
    def max_sub_array(nums: List[int]) -> int:
        max_current = max_global = nums[0]
        for num in nums[1:]:
            max_current = max(num, max_current + num)
            max_global = max(max_global, max_current)
        return max_global
    
    modified_nums = nums * k
    max_sum_repeated = max_sub_array(modified_nums)
    return max_sum_repeated

# Check function with provided data points
def check_solution():
    assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
    assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
    assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
    print("All checks passed!")

check_solution()
