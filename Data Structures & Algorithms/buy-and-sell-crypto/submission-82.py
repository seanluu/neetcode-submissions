class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        # choose a single day to buy and choose a diff day to sell it

        # return max profit we can achieve

        # have option of making no transactions, so profit is 0

        # can be sliding window since we want to choose the best day
        # to buy and sell at, it's a defined window/day always

        # l being the buy day (cheapest so far)
        # r being the sell day

        # buy has to come before sell

        maxProfit = 0

        l = 0

        # iterate through every price once
        for r in range(len(prices)):
            if prices[r] > prices[l]: # if sell > buy
                profit = prices[r] - prices[l] # calculate profit aka difference between sell and buy day
                maxProfit = max(maxProfit, profit) # keep the best profit so far
            else:
                l = r # found a cheaper (or equal) price, buy here instead
        return maxProfit

        # tc: O(n), iterate through every price once
        # r visits each of the n days once with constant work each
        # sc: O(1), only maxProfit, l, r, profit, no matter how many prices there are