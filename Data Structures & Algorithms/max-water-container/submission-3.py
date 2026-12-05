class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        left, right = 0, n-1

        curr_water = (right - left) * min(heights[left], heights[right])

        max_water = curr_water

        while left < right:
            if heights[left + 1] > heights[left]:
                left += 1
                curr_water = (right - left) * min(heights[left], heights[right])
                if curr_water >= max_water:
                    max_water = curr_water
                continue
            if heights[right - 1] > heights[right]:
                right -= 1
                curr_water = (right - left) * min(heights[left], heights[right])
                if curr_water >= max_water:
                    max_water = curr_water
                continue
            left += 1
            right -= 1
        return max_water

            