class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        left, right = 0, n-1

        curr_water = (right - left) * min(heights[left], heights[right])

        max_water = curr_water

        while left < right:
            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1
            curr_water = (right - left) * min(heights[left], heights[right])
            if curr_water >= max_water:
                max_water = curr_water
        return max_water

            