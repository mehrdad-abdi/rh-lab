def max_sub_array_sum_repeated(arr, k, n):
    max_sum = float('-inf')
    current_sum = 0
    for i in range(n):
        current_sum += arr[i]
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
    # Calculate the sum of repeated array
    repeated_sum = max_sum * k
    # Calculate the sum of all subarrays in the repeated array
    total_sum = repeated_sum * (n + 1)
    # Subtract the sum of the smallest subarray
    smallest_subarray_sum = min([sum(arr[j * n:(j + 1) * n]) for j in range(k)])
    # Return the maximum of the repeated sum and the total sum minus the smallest subarray sum
    return max(repeated_sum, total_sum - smallest_subarray_sum)
