def max_sub_array_sum_repeated(arr, n, k):
    max_sum = float('-inf')
    current_sum = 0

    for i in range(n):
        current_sum = max(arr[i], current_sum + arr[i])
        max_sum = max(max_sum, current_sum)

    # Calculate the contribution of the repeating part of the array
    repeat_part = max_sum * k
    # Calculate the maximum sum of the non-repeating part of the array
    non_repeat_part = 0

    for i in range(n):
        non_repeat_part += max(0, arr[i])

    # Return the maximum sum of the repeated and non-repeating parts
    return repeat_part + non_repeat_part
