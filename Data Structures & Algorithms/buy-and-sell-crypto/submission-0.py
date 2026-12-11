class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1 # left=buy right=sell

        maxP = 0

        while r < len(prices):
            # profitable? 
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                maxP = max(maxP, profit)
            else:
                l = r # we want to shift it all the way tot he right because we found the lowest price pretty much
            r += 1
        return maxP


                