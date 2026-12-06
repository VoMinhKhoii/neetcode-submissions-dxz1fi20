class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        left, right = 0, 1
        max_profit, curr_profit = 0, 0

        while right < n:
            curr_profit = prices[right] - prices[left]
            if curr_profit >= max_profit:
                max_profit = curr_profit
            if prices[right] <= prices[left]:
                left = right
            right += 1
    
        return max_profit