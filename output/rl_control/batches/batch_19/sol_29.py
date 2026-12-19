def is_majority(arr, n, element):
    # Use a dictionary to count occurrences of each element
    count_dict = {}
    for i in range(n):
        if arr[i] in count_dict:
            count_dict[arr[i]] += 1
        else:
            count_dict[arr[i]] = 1
    # Check if the count of the element is greater than n/2
    return count_dict.get(element, 0) > n // 2
