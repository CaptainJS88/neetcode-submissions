class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # brute force solution is to iterate through all nums
        maxArea = 0
        # for i in range(len(heights)):
        #     for j in range(i + 1, len(heights)):
        #         currentArea = min(heights[i], heights[j]) * (j - i)
        #         if currentArea > maxArea:
        #             maxArea = currentArea

        # return maxArea

        left = 0
        right = len(heights) - 1

        while left < right:
            currentArea = min(heights[left], heights[right]) * (right - left)  
            if currentArea > maxArea: 
                maxArea = currentArea

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

        return maxArea      