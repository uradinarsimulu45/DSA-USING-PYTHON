def missing_number(arr):
    for i in range(len(arr)+1):
        if i not in arr:
            return i
arr = [0,1,2,3,5,6,7]
print(missing_number(arr))        
        