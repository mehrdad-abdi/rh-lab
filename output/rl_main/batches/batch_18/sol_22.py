import math

def area_tetrahedron(side_length):
    # Using the formula for the area of a tetrahedron with edge length 'a'
    # Area = (sqrt(3) / 4) * side_length^2
    return (math.sqrt(3) / 4) * (side_length ** 2)
