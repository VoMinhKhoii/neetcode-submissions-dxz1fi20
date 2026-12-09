class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0]) if rows > 0 else 0

        n = rows * cols

        left, right = 0, n - 1

        while left <= right:
            mid = (left + right) // 2
            mid_row, mid_col = (mid // rows) - 1, mid % cols
            
            if matrix[mid_row][mid_col] == target:
                return True

            if matrix[mid_row][mid_col] > target:
                right = mid - 1
            elif matrix[mid_row][mid_col] < target:
                left = mid + 1
            
        return False
            
            