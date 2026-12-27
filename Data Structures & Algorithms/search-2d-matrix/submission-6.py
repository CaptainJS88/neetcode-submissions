class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def rangeOfRow(row: List[int]) -> List[int]: 
            return [row[0], row[-1]]
        
        def performBinarySearch(row: List[int], target: int) -> bool:
            left = 0
            right = len(row) - 1

            while left <= right:
                mid = (left + right) // 2

                if target == row[mid]:
                    return True
                elif target < row[mid]:
                    right = mid - 1
                else:
                    left = mid + 1

            return False

        left = 0
        right = len(matrix) - 1

        while left <= right:
            mid = (left + right) // 2
            rangeArray = rangeOfRow(matrix[mid])

            if target >= rangeArray[0] and target <= rangeArray[1]:
                return performBinarySearch(matrix[mid], target)
            elif target < rangeArray[0]:
                right = mid - 1
            else:
                left = mid + 1

        return False