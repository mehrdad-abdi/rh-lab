def find_substring(lst, substring):
    # Iterate through each string in the list
    for string in lst:
        # Check if the substring is present in the current string
        if substring in string:
            return True
    # If the loop completes without finding the substring, return False
    return False
