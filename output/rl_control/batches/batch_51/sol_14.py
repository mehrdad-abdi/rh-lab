def count_reverse_pairs(arr):
    arr_dict = {}
    count = 0
    for i in range(len(arr)):
        reversed_str = arr[i][::-1]
        if reversed_str in arr_dict:
            count += arr_dict[reversed_str]
        if arr[i] in arr_dict:
            arr_dict[arr[i]] += 1
        else:
            arr_dict[arr[i]] = 1
    return count
