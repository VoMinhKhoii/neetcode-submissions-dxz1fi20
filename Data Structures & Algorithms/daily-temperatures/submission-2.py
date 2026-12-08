class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        n = len(temperatures)

        res = [0] * n
        for idx, val in enumerate(temperatures):
            if not stack:
                stack.append((idx, val))
                continue
            
            top_idx, top_val = stack[-1]
            
            while stack and val > stack[-1][1]:
                top_idx, top_val = stack.pop()

                res[top_idx] = idx - top_idx

            stack.append((idx, val))
        return res