def second_largest(nums):
    if(len(nums) < 2):
        return "need more elements"
    sorted_ele = sorted(nums,reverse = True)
    return sorted_ele[1]
nums = [1,2,3,4,5]
print("the second largest element is:",second_largest(nums))