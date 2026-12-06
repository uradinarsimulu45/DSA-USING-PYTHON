def second_largest(nums):
    if(len(nums) <2):
        return "need more elements"
    sorted_element = sorted(nums,reverse =True)
    return sorted_element[1]
nums = [1,2,3,4,5]
second_largest(nums)
