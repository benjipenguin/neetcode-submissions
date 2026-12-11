class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #brute forces method
        # max_profit = 0
        # l = len(prices)
        # for i in range(0, l):
        #     for j in range(i+1, l):
        #         profit = prices[j] - prices[i]
        #         max_profit = max(profit, max_profit)
        # return max_profit
        l , r = 0, 1
        max_profit = 0 
        while r < len(prices):
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                max_profit = max(max_profit, profit)
            else :
                l = r
            r += 1
        return max_profit
        