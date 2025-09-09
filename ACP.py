# Method 1: direct multiplication
def multiply_direct(n,m):
    return n * m


# Method 2: indirect multiplication
def multiply_indirect(n,m):
    result = 0
    for i in range(n):   # run loop n times
        result += m
    return result