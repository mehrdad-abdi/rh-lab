def count_reverse_pairs(arr):
    # Initialize a counter for reverse pairs
    count = 0
    
    # Iterate through the array
    for i in range(len(arr)):
        # Iterate through the array from the end to avoid counting the same pair twice
        for j in range(len(arr) - 1, i, -1):
            # Check if the current string is the reverse of the string at index j
            if arr[i] == arr[j][::-1]:
                # Increment the count if a reverse pair is found
                count += 1
    
    # Return the total count of reverse pairs
    return count
