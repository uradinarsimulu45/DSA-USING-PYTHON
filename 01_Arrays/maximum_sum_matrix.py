def maximum(matrix):
    max_sum = float("-inf")
    max_ind = -1

    for i in range(len(matrix)):
        row_sum = sum(matrix[i])

        if row_sum > max_sum:
            max_sum = row_sum
            max_ind = i

    return max_sum, max_ind


matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

max_sum, max_ind = maximum(matrix)

print("Max sum:", max_sum)
print("Max index:", max_ind)