def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    dist = 0

    for x,y in zip(a,b):
        dist += (y - x)**2

    return dist ** 0.5
