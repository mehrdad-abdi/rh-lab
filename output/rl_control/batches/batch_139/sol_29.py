def find_substring(lst, substring):
    for item in lst:
        if substring in item:
            return True
    return False

# Check function with provided data points
assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
