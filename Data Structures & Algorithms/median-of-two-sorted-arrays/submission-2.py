class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        total = []

        total = nums1 + nums2

        total.sort()
        n = len(total) 

        if len(total) % 2 != 0:
            return total[n//2]
        else:
            return ((total[n//2 - 1] ) + (total[n//2]))/2

        