def move_num(s):
    # Find all numbers in the string
    nums = [char for char in s if char.isdigit()]
    # Remove all numbers from the string
    s = ''.join([char for char in s if not char.isdigit()])
    # Append all numbers to the end of the string
    return s + ''.join(nums)
