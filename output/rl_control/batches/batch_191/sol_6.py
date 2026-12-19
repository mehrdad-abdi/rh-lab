def find_substring(string_list, target_substring):
    for string in string_list:
        if target_substring in string:
            return True
    return False

# Test cases
assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
