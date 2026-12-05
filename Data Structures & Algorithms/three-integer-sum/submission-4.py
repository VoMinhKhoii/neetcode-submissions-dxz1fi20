class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = set()

        for idx, val in enumerate(nums):
            target = 0 - val
            left, right = idx + 1, n-1

            while left < right:
                if nums[left] + nums[right] > target:
                    right -= 1
                    continue
                elif nums[left] + nums[right] < target:
                    left += 1
                    continue
                if nums[left] + nums[right] == target:
                    res.add((val, nums[left], nums[right]))
                    left += 1
        return [list(t) for t in res]