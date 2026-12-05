class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n = len(numbers)
        left, right = 0, n-1
        curr_total = numbers[left] + numbers[right]

        # if target > numbers[right] + numbers[right - 1]:
        #     return False
        if curr_total == target:
            return [left + 1, right + 1]

        while curr_total != target and left < right:
            
            curr_total = numbers[left] + numbers[right]

            if curr_total == target:
                return [left + 1, right + 1]

            if curr_total <= target:
                left += 1
            else:
                right -= 1

        