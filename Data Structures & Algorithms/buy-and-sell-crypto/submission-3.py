# [7,1,5,3,6,4]
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1 
        maxP = 0

        while r < len(prices): # 1
            # if prices[l] < prices[r]: # 7 !< 1
            if prices[r] > prices[l]:
                profit = prices[r] - prices[l] # 4
                maxP = max(maxP, profit) # 4
            else:
                l = r # 2
            r +=1 # 2
        return maxP
