class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit=0
        for b in range(len(prices)):
            for s in range(b+1,len(prices)):
                if (prices[s]-prices[b]) > max_profit:
                    max_profit = prices[s]-prices[b]
        
        return max_profit