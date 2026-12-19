def is_majority(arr, n, element):
    # Calculate the threshold for the majority element
    threshold = n // 2
    # Initialize variables to count occurrences of the element and the previous element
    count = 0
    prev_element = None
    # Iterate through the array
    for i in range(n):
        # If the current element is the same as the previous one
        if arr[i] == prev_element:
            count += 1
        else:
            # Reset the count for a new element
            count = 1
            prev_element = arr[i]
        # Check if the count exceeds the threshold
        if count > threshold:
            return True
    # If no majority element is found, return False
    return False
