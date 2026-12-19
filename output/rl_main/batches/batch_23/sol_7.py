def max_sub_array_sum_repeated(arr, k, n):
    def max_sub_array_sum(arr):
        current_sum = 0
        max_sum = float('-inf')
        for num in arr:
            current_sum += num
            max_sum = max(max_sum, current_sum)
            if current_sum < 0:
                current_sum = 0
        return max_sum
    
    total_sum = sum(arr) * k
    max_sum = max_sub_array_sum(arr)
    return total_sum if max_sum < total_sum else max_sum
