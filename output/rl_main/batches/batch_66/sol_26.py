def find_substring(arr, str):
    for i in range(len(arr)):
        if arr[i].find(str) != -1:
            return True
    return False
