import math

def area_tetrahedron(side_length):
    # The formula for the surface area of a regular tetrahedron is 3 * sqrt(3) * a^2
    return 3 * math.sqrt(3) * side_length ** 2
