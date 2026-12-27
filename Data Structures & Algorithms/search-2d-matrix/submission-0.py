class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def rangeOfRow(row: List[int]) -> List[int]: 
            return [row[0], row[-1]]
        
        def performBinarySearch(row: List[int], target: int) -> bool:
            left = 0
            right = len(row) - 1

            if left > right:
                return False

            while left <= right:
                mid = (left + right) // 2

                if target == row[mid]:
                    return True
                
                if target < row[mid]:
                    right = mid - 1
                
                if target > row[mid]:
                    left = mid + 1

            return False

        left = 0
        right = len(matrix) - 1

        if left > right:
            return False

        while left <= right:
            mid = (left + right) // 2
            rangeArray = rangeOfRow(matrix[mid])

            if target >= rangeArray[0] and target <= rangeArray[1]:
                return performBinarySearch(matrix[mid], target)
            
            if target < rangeArray[0]:
                right = mid - 1
            
            if target > rangeArray[1]:
                left = mid + 1
        return False

                



