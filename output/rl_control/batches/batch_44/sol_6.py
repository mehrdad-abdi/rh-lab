def max_sub_array_sum_repeated(arr, k, n):
    def max_sub_array_sum(arr):
        if not arr:
            return 0
        max_sum = current_sum = arr[0]
        for i in range(1, len(arr)):
            current_sum = max(arr[i], current_sum + arr[i])
            max_sum = max(max_sum, current_sum)
        return max_sum

    # Calculate the sum of repeated array
    repeated_sum = sum(arr) * k

    # Calculate the sum of the first n elements of the repeated array
    first_n_elements_sum = sum(arr[:n])

    # Calculate the maximum subarray sum in the repeated array
    repeated_array_max_sum = max_sub_array_sum(repeated_sum)

    # Calculate the maximum subarray sum in the first n elements of the repeated array
    first_n_elements_max_sum = max_sub_array_sum(first_n_elements_sum)

    # The maximum subarray sum in the modified array
    max_sub_array_sum_modified = max(repeated_array_max_sum, first_n_elements_max_sum)

    return max_sub_array_sum_modified
