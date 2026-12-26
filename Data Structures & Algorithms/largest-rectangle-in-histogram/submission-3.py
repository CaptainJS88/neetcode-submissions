class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxHeight = max(heights)
        maxArea = 0
        tempArray = []
        for idx in range(maxHeight + 1):
            for h in heights:
                if h >= idx:
                    tempArray.append(idx)
                else:
                    tempArray.append(0)

            target = 0
            result = [list(group) for key, group in groupby(tempArray, lambda x: x == target) if not key]

            for res in result:
                area = sum(res)
                if area > maxArea:
                    maxArea = area


            tempArray = []
        return maxArea

        
       




