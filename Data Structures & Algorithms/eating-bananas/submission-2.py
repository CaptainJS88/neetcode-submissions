class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        slowestEatingRate = float('inf')

        # Mid is the eating rate
        while left <= right:
            mid = (left + right) // 2
            temp = []

            for pile in piles:
                timeTakenPerPile = math.ceil(pile/mid)
                temp.append(timeTakenPerPile)
            
            if sum(temp) <= h:
                if mid < slowestEatingRate:
                    slowestEatingRate = mid

                right = mid - 1
            
            if sum(temp) > h:
                left = mid + 1
            
        return slowestEatingRate


        
        




        