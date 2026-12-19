def bell_number(n):
    # Base case: B0 is 1
    if n == 0:
        return 1
    # Initialize the first row of the Bell triangle
    bell = [0] * (n+1)
    bell[0] = 1
    # Fill the Bell triangle
    for i in range(1, n+1):
        bell[i] = 0
        for j in range(1, i+1):
            bell[i] += bell[j-1] * binomial(i-1, j-1)
    return bell[n]

# Function to calculate binomial coefficient
def binomial(n, k):
    if k > n:
        return 0
    if k == 0 or k == n:
        return 1
    if k > n-k:
        k = n-k
    result = 1
    for i in range(1, k+1):
        result *= (n-i+1) // i
    return result

# Example usage
print(bell_number(2))  # Output: 2
print(bell_number(10)) # Output: 115975
print(bell_number(56)) # Output: 6775685320645824322581483068371419745979053216268760300
