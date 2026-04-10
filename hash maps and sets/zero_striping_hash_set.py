def zero_striping_hash_sets(matrix:list[list[int]])->list[list[int]]:
    if not matrix or not matrix[0]:
        return
    m, n = len(matrix), len(matrix[0])
    zero_rows, zero_cols = set(), set()

    for r in range(m):
        for c in range(n):
            if matrix[r][c] == 0:
                zero_rows.add(r)
                zero_cols.add(c)
        
    for r in range(m):
        for c in range(n):
            if r in zero_rows or c in zero_cols:
                matrix[r][c] = 0
    return matrix


matrix = [[1,2,3],[4,5,6]]
result = zero_striping_hash_sets(matrix)
print(result)