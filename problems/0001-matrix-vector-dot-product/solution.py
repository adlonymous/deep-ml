def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    if len(a[0]) != len(b):
        return -1
    dotproduct = []
    for i in range(0, len(a)):
        vec = a[i]
        sum = 0
        for j in range(0, len(vec)):
            sum += vec[j]*b[j]
        dotproduct.append(sum)
    return dotproduct
        
