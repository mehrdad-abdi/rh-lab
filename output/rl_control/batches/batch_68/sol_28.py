def is_majority(arr, n, element):
    left_index = 0
    right_index = n - 1
    
    while left_index <= right_index:
        mid_index = left_index + (right_index - left_index) // 2
        
        if arr[mid_index] == element:
            left_index = mid_index
            right_index = mid_index
            while left_index > 0 and arr[left_index - 1] == element:
                left_index -= 1
            while right_index < n - 1 and arr[right_index + 1] == element:
                right_index += 1
            return (right_index - left_index + 1) > n // 2
        
        elif arr[mid_index] < element:
            left_index = mid_index + 1
        else:
            right_index = mid_index - 1
            
    return False
