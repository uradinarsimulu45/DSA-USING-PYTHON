def sums(nums, target):
    seen = {}

    for i in range(len(nums)):
        diff = target - nums[i]

        if diff in seen:
            return [seen[diff], i]

        seen[nums[i]] = i

    return []

nums = [1, 2, 3, 4, 4, 5, 6]
target = 5

print(sums(nums, target))