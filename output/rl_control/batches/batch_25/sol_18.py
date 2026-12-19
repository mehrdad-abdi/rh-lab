import math

def area_tetrahedron(side):
    # The formula for the area of a tetrahedron with side length 'a' is:
    # A = sqrt(3) * a^2 / 4
    area = math.sqrt(3) * side**2 / 4
    return area
