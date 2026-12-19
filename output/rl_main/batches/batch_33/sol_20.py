import re
import collections

def move_num(s):
    # Use regular expression to find all digits in the string
    digits = re.findall(r'\d+', s)
    # Use a Counter to count the occurrences of each digit
    digit_counts = collections.Counter(digits)
    # Remove digits from the string and add them back at the end in their original order
    cleaned_s = re.sub(r'\d+', '', s)
    for digit, count in digit_counts.items():
        cleaned_s += digit * count
    return cleaned_s
