def twodmatrix(matrix, target):
    rows = len(matrix)
    col = len(matrix[0])
    low = 0
    high = (rows * col) - 1
    while low <= high:
        mid = (low + high) // 2
        # Convert 1D index into 2D index
        row = mid // col
        column = mid % col
        middle_value = matrix[row][column]
        if middle_value == target:
            return True
        elif middle_value < target:
            low = mid + 1
        else:
            high = mid - 1
    return False
matrix = [
    [1, 3, 5],
    [7, 9, 11],
    [13, 15, 17]
]
target = 11
print(twodmatrix(matrix, target))