def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if len(b) != len(a[0]):
        return -1
    fresult = [[sum(A * B for A, B in zip(row_a, col_b)) 
           for col_b in zip(*b)] 
          for row_a in a]

    return fresult

