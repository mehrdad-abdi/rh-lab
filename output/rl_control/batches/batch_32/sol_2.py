def max_sub_array_sum_repeated(arr, k, n):
    max_sum = float('-inf')
    current_sum = 0

    for i in range(n):
        current_sum += arr[i]
        if current_sum > max_sum:
            max_sum = current_sum
        if current_sum < 0:
            current_sum = 0

    # Calculate the sum of the repeated array
    repeated_sum = max_sum * k
    # Calculate the sum of the overlapping part if there is any
    overlapping_sum = sum(arr[:n])

    # The maximum sum is the sum of the repeated array minus the overlapping part
    return max(repeated_sum, overlapping_sum)
