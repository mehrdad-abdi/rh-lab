def comb_sort(lst):
    gap = len(lst)
    shrink_factor = 1.3
    while gap > 1 or any(lst[i] > lst[i + 1] for i in range(len(lst) - 1)):
        gap = int(gap / shrink_factor)
        if gap < 1:
            gap = 1
        for i in range(len(lst) - gap):
            if lst[i] > lst[i + gap]:
                lst[i], lst[i + gap] = lst[i + gap], lst[i]
    return lst

# Check function
def check_comb_sort():
    assert comb_sort([5, 15, 37, 25, 79]) == [5, 15, 25, 37, 79]
    assert comb_sort([41, 32, 15, 19, 22]) == [15, 19, 22, 32, 41]
    assert comb_sort([99, 15, 13, 47]) == [13, 15, 47, 99]
    print("All tests passed!")

check_comb_sort()
