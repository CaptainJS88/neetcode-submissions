class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index_map = {}
        for i in range(len(nums)):
            remainder = target - nums[i]
            if remainder in index_map:
                return [index_map[remainder], i]
            index_map[nums[i]] = i