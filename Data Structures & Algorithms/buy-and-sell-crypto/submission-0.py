class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        for index, price in enumerate(prices[:-1]):
            max_right = prices[index + 1:]
            max_num = max(max_right)
            profit = max_num - price

            if (max_num - price) > max_profit:
                max_profit = profit
                print(max_profit, "max profit")
        
        return max_profit

        