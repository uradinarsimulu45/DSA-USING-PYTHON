def dublicate(nums):
    unq = []
    for num in nums:
        if num not in unq:
            unq.append(num)
    return unq

nums = [1, 2, 3, 4, 5, 5, 5, 6, 7, 7, 7, 8]
dublicate(nums)