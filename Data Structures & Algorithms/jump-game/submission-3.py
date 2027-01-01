class Solution:
    def canJump(self, nums: List[int]) -> bool: 
        if not nums:
            return
        if len(nums) == 1:
            return True

        if nums[0] == 0:
            return False

        n = len(nums)
        goal_index = len(nums) - 1

        # Loop backwards from 2nd last element in array
        for i in range(n - 2, -1, -1):
            if i + nums[i] >= goal_index:
                goal_index = i

        return goal_index == 0