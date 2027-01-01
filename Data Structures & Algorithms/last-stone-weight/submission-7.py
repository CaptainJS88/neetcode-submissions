import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)
        print(stones, "heap max")

        if len(stones) == 0:
            return 0
        
        while len(stones) > 1:
            # remove the first 2 elements
            num1 = heapq.heappop_max(stones)
            num2 = heapq.heappop_max(stones)

            smash = abs(num1 - num2)

            if smash > 0:
                heapq.heappush_max(stones, smash)
        if stones:
            return stones[0]
        else:
            return 0
            


        
       
       


        