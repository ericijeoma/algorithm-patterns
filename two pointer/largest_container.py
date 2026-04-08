def largest_container(heights: list[int]) -> int:
    left, right =0, len(heights)-1
    max_water = 0

    while (left < right):
        water = min(heights[left], heights[right]) * (right-left)
        max_water = max(max_water, water)

        if (heights[left] < heights[right]):
            left += 1
        elif (heights[left] > heights[right]):
            right -=1
        else:
            left += 1
            right -= 1
    return max_water

heights = [3,2,1]
result = largest_container(heights)
print(result)