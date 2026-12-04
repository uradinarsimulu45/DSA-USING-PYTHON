def smallest_element(nums):
    min_element = nums[0]
    for num in nums:
        if num < min_element:
            min_element = num
    return min_element
nums = [1,22,3,44,55,6,7,8]
print("smallest element is:",smallest_element(nums))
