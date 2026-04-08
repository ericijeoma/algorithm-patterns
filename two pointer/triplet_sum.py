def pair_sum_sorted_all_pairs(nums: list[int], start: int, target: int) -> list[int]:
    pairs = []
    left, right = start, len(nums) - 1
    while left < right:
        sum = nums[left] + nums[right]
        if sum == target:
            pairs.append([nums[left], nums[right]])
            left += 1
            while left < right and nums [left] == nums[left -1]:
                left += 1
        elif sum < target:
            left += 1
        else:
            right -= 1

    return pairs


def triplet_sum(nums: list[int]) -> list[list[int]]:
    triplets = []
    nums.sort()
    length_of_list = len(nums)
    for i in range(length_of_list):
        if nums[i] > 0:
            break
        if i > 0 and nums[i] == nums [i -1]:
            continue
        if length_of_list > 1:
            pairs = pair_sum_sorted_all_pairs(nums, i + 1, -nums[i])
            for pair in pairs:
                triplets.append([nums[i]] + pair)
    # print(triplets)
    return triplets


nums = [0,0,1,-1,1,-1]
triplet_sum(nums)