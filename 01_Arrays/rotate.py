def non_zeros(nums):
    n = len(nums)
    non_zeros = [num for num in nums if num != 0]
    zeros = n-len(non_zeros)
    result = non_zeros + [0]*zeros
    for i in range(n):
        nums[i] = result[i]
    return nums

nums = [1,0,2,0,3,4,5,6,7,]
non_zeros(nums)