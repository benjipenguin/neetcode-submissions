class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        l = len(prices)
        for i in range(0, l):
            for j in range(i+1, l):
                profit = prices[j] - prices[i]
                max_profit = max(profit, max_profit)
        return max_profit
        