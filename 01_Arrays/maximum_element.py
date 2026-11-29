def largest_element(nums):
    max_element = nums[0]
    for num in nums:
        if num > max_element:
            max_element = num
    return max_element
nums = [1,22,3,44,55,6,7,8]
print("largest element is:",largest_element(nums))
