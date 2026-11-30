class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_val = float('inf')
        profit=0
        for p in prices:
            min_val = min(min_val,p)
            profit = max(profit,p - min_val)
        return profit