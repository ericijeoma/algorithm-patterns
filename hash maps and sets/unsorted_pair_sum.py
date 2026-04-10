def pair_sum_unsorted(nums:list[int], target: int)->list[int]:
    hashmap = {}

    for i, x in enumerate(nums):
        if (target - x in hashmap):
            return[hashmap[target -x], i]
        hashmap[x] = i
    return []

nums = [-10, 5, 15, -5]
target = 10
result = pair_sum_unsorted(nums, target)
print(result)