def movezeros(arr):
    n = len(arr)
    non_zeros = [num for num in arr if num != 0]
    zeros = n-len(non_zeros)
    result = non_zeros + [0]*zeros
    for i in range(n):
        arr[i] = result[i]
    return arr
arr = [1,2,0,3,0,4,5,1,2,3,4,5]
print(movezeros(arr))