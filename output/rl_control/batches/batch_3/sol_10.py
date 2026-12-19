def max_sub_array_sum_repeated(arr, k, n):
    # Convert the array to a string to easily repeat it
    str_arr = ''.join(map(str, arr))
    
    # Create a new array by repeating the string k times
    repeated_arr = str_arr * k
    
    # Split the repeated array into individual numbers
    num_arr = repeated_arr.split()
    
    # Convert the list of strings to integers
    int_arr = [int(num) for num in num_arr]
    
    # Calculate the sum of the maximum subarray
    max_sum = max(sum(num_arr[:i]) for i in range(1, len(int_arr) + 1))
    
    return max_sum
