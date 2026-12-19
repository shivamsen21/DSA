### brute force solution

# def twoSum(nums, target):
#     n = len(nums)

#     for i in range(n):
#         for j in range(i + 1, n):
#             if nums[i] + nums[j] == target:
#                 return [i, j]

# print(twoSum([2, 7, 11, 15], 9))


### optimized solution
def twoSum(nums, target):
    seen = {}

    for i in range(len(nums)):
        remaining = target - nums[i]

        if remaining in seen:
            return [seen[remaining], i]

        seen[nums[i]] = i

print(twoSum([2, 7, 11, 15], 9))