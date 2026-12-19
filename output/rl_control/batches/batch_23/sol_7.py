def max_sub_array_sum_repeated(arr, k, repeat):
    def max_sub_array_sum(arr):
        current_sum = 0
        max_sum = float('-inf')
        for num in arr:
            current_sum += num
            if current_sum < 0:
                current_sum = 0
            max_sum = max(max_sum, current_sum)
        return max_sum
    
    total_sum = sum(arr) * repeat
    temp_arr = arr + arr
    max_sum = max_sub_array_sum(temp_arr)
    return max_sum if max_sum > total_sum else total_sum
