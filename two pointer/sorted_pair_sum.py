def pair_sum_sorted(nums: list[int], target:int) -> list[int]:
    left = 0 #first pointer
    right = len(nums) -1 # second pointer

    while left < right:
        sum = nums[left] + nums[right]

        if sum < target:
            left += 1 #move left
        elif sum > target:
            right -= 1 #move right
        else:
            # print([left, right])
            return[left, right]
    return []

nums = [-3,-2,-1]
target = -5
pair_sum_sorted(nums, target)