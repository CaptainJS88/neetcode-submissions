class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # We can run a pointer across the list and check if target - value at pointer 
        # exists in the rest of the array (slice). If it does, we find its index and return 
        # the pointer and index

        index1 = 0
        index2 = 0

        left = 0
        right = len(numbers) - 1

        while left < right: 
            current_sum = numbers[left] + numbers[right]
            if current_sum > target:
                right -= 1
            elif current_sum < target:
                left += 1
            else:
                return [left + 1, right + 1]
        