def spiral(matrix):
    res = []

    while matrix:
        # Left to right
        res += matrix.pop(0)

        # Top to bottom
        if matrix and matrix[0]:
            for row in matrix:
                res.append(row.pop())

        # Right to left
        if matrix:
            res += matrix.pop()[::-1]

        # Bottom to top
        if matrix and matrix[0]:
            for row in reversed(matrix):
                res.append(row.pop(0))

    return res


matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(spiral(matrix))