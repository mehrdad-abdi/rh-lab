def is_majority(arr, n, element):
    # Check if the element is at least n/2 positions away from the start and end
    start, end = 0, n - 1
    
    while start <= end:
        # Calculate the mid index
        mid = (start + end) // 2
        
        # If the element is at the mid index
        if arr[mid] == element:
            # Check if the element is at least n/2 positions away from the start
            if mid == 0 or arr[mid - 1] != element:
                return True
            # Check if the element is at least n/2 positions away from the end
            if mid == n - 1 or arr[mid + 1] != element:
                return True
            # If the element is not at least n/2 positions away from the start and end
            return False
        # If the element is less than the mid element
        elif arr[mid] < element:
            start = mid + 1
        # If the element is greater than the mid element
        else:
            end = mid - 1
    
    # If the element is not found in the array
    return False
