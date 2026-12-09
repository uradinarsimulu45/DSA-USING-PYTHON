def transposematrix(matrix):
    m = len(matrix)
    n = len(matrix[0])
    result = [[0]*m for _ in range(n)]
    for i in range(m):
        for j in range(n):
            result[j][i] = matrix[i][j]

    return result
matrix = [[1,2,3],[4,5,6],[7,8,9]]
print(transposematrix(matrix))