class Solution:
    def trap(self, height: List[int]) -> int:
        # Water can only be trapped between 2 pillars. They can be of different length.
        # The image shows a grid. Like a matrix? Can we use a matrix here?
        # We can make a matrix of dimensions using max of the 'height' array and length

        if not height:
            return 0
        
        maxRight = []
        maxLeft = []
        res = 0

        for idx, h in enumerate(height):
            if idx == 0:
                maxLeft.append(0)
            else: 
                if height[idx-1] > maxLeft[-1]:
                    maxLeft.append(height[idx-1])
                else:
                    maxLeft.append(maxLeft[-1])

        for idx in range(len(height) - 1, -1, -1):
            if idx == len(height) - 1:
                maxRight.append(0)
            else:
                if height[idx+1] > maxRight[-1]:
                    maxRight.append(height[idx+1])
                else: 
                    maxRight.append(maxRight[-1])

        maxRight.reverse()

        for i in range(len(height)):
            waterLevel = min(maxLeft[i], maxRight[i]) - height[i]
            if waterLevel < 0: 
                continue
            else: 
                res += waterLevel
        
        return res
        
      