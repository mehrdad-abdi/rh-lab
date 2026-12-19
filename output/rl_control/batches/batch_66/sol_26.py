def find_substring(arr, substr):
    for item in arr:
        if substr in item:
            return True
    return False
