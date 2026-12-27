class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        flat = [item for row in matrix for item in row]
        
        left = 0
        right = len(flat) - 1

        if left > right:
            return False

        while left <= right:
            mid = (left + right) // 2

            if target == flat[mid]:
                return True
            
            if target < flat[mid]:
                right = mid - 1
            
            if target > flat[mid]:
                left = mid + 1

        return False
