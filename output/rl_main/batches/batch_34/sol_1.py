import math

def area_tetrahedron(side):
    a, b, c, d, e, f = side, side, side, side, side, side
    s = (a + b + c + d) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c) * (s - d))
