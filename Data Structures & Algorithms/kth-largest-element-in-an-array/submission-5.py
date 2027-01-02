class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify_max(nums)
        i = 1

        while i <= k:
            if i == k:
                return heapq.heappop_max(nums)
            
            largest = heapq.heappop_max(nums)
            i += 1
        