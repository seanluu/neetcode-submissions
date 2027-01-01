class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        # choose a single day to buy one coin, choose a diff day to sell it
        # we want to return the max profit that we can achieve

        # also choice to make no transactions, so prof = 0

        # signals: buy on one day, sell on a LATER day (order matters, l < r) 
        # + max profit -> sliding window, l = cheapest buy so far

        maxProfit = 0 # make no transactions

        l = 0 # buy day, always the cheapest price seen so far

        # r = sell day, try every day as a sell day
        for r in range(len(prices)):
            if prices[l] < prices[r]: # if sell > buy
                profit = prices[r] - prices[l] # calculate profit by taking the difference between sell and buy
                maxProfit = max(maxProfit, profit) # take best profit we've seen so far
            else:
                l = r # found a cheaper (or equal) price, buy here instead
        return maxProfit # return final best time to buy and sell stock

        # tc: O(n), the for loop for r runs once per day (n times), O(1) work each, 
        # l only jumps forward so it adds nothing extra

        # sc: O(1), l, r, maxProfit, profit are just 4 ints, 
        # we don't create any data structure, and nothing grows with the size of prices