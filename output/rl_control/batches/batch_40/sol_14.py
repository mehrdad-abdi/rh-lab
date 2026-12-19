def is_majority(sorted_array, n, element):
    left, right = 0, n - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_array[mid] == element:
            # Check if the element is the majority
            if mid == 0 or sorted_array[mid - 1] != element:
                return True
            else:
                # Move left to the last occurrence of the element
                left = mid - 1
        elif sorted_array[mid] < element:
            left = mid + 1
        else:
            right = mid - 1
    return False
