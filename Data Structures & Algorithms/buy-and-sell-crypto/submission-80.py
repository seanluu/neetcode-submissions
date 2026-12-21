class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        # we choose only a single day to buy then a diff day to sell for a profit
        # essentially sliding window here

        l = 0

        maxProfit = 0

        for r in range(len(prices)):
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                maxProfit = max(maxProfit, profit)
            else:
                l = r
        return maxProfit