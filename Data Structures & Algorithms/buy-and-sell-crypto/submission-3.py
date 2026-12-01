class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, pr = 0, 0
        for r in range(1, len(prices)):
            if prices[r] < prices[l]:
                l = r
            else:
                pr = max(pr, prices[r] - prices[l])
        return pr
        