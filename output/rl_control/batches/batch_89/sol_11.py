def remove_Occ(s, char):
    s_list = list(s)
    first_index = s_list.index(char)
    last_index = s_list.rindex(char)
    if first_index == last_index:
        return ''.join(s_list[:first_index]) + ''.join(s_list[first_index + 1:])
    else:
        s_list.insert(first_index, char)
        s_list.insert(last_index + 1, char)
        return ''.join(s_list[:last_index]) + ''.join(s_list[last_index + 2:])

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
