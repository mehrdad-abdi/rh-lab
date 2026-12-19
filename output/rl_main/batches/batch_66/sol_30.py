def find_substring(words, target):
    for word in words:
        if target in word:
            return True
    return False
