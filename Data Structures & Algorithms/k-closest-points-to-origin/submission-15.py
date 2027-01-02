import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # we can use min heap
        temp = []
        res = []

        for i in range(len(points)):
            distance = math.sqrt((points[i][0]**2 + points[i][1]**2))
            temp.append((distance, points[i]))

        heapq.heapify(temp)

        for i in range(k):
            minVal = heapq.heappop(temp)
            res.append(minVal[1])
        
        return res



        
    
