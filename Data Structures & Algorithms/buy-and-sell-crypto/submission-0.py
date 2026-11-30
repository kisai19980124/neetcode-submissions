class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        for i in range(0,len(prices)-1):
            if i >= len(prices)-2:
                profit_now = prices[i+1] - prices[i]
            else:
                profit_now = max(prices[i+1:]) - prices[i]
            if profit_now > profit:
                profit = profit_now
        if profit <= 0:
            return 0
        else:
            return profit