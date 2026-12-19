def remove_Occ(s, c):
    """
    Removes the first and last occurrence of the specified character from the string.

    :param s: The input string from which to remove the character.
    :param c: The character to remove from the string.
    :return: The modified string with the first and last occurrences of the character removed.
    """
    first_index = s.find(c)
    last_index = s.rfind(c)
    
    if first_index != -1 and last_index != -1 and first_index != last_index:
        return s[:first_index] + s[first_index + 1:last_index] + s[last_index + 1:]
    else:
        return s

# Check function with provided data points
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
