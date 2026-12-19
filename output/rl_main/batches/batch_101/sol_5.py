from typing import List

def max_sum(arr: List[int]) -> int:
    n = len(arr)
    up = [arr[i] for i in range(n)]
    down = [arr[i] for i in range(n)]
    
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i] and up[i] < up[j] + arr[i]:
                up[i] = up[j] + arr[i]
    
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[j] < arr[i] and down[i] < down[j] + arr[i]:
                down[i] = down[j] + arr[i]
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, up[i] + down[i] - arr[i])
    
    return max_sum
