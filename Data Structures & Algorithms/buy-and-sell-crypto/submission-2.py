class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        maxP = 0

        for price in prices:
            if price < buy:
                buy = price
            if price - buy > maxP:
                maxP = price - buy
        return maxP

            