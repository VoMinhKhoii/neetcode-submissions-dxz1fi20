class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)

        left, right = 0, n - 1

        while left <= right:
            mid = (left + right) // 2
            
            if nums[mid] == target:
                return mid

            if nums[mid] > target:
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            
        return -1