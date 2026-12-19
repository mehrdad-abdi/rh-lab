def find_Volume(a, b, c):
    # The formula for the volume of a triangular prism is (Base Area) * Height
    # The area of a triangle is 0.5 * base * height
    # Therefore, the volume is (0.5 * base * height) * height
    # Simplifying, we get (0.5 * base * height)^2
    return 0.5 * a * b * c ** 2
