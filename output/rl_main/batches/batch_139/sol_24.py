def find_substring(arr, str):
    for item in arr:
        if str in item:
            return True
    return False
