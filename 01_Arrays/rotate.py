def rotate(arr,k):
    n = len(arr)
    rotate = k%n
    for _ in range(rotate):
        last_ele = arr.pop()
        arr.insert(0,last_ele)
    return arr

arr = [1,2,3,4]
k = 2
rotate(arr,k)