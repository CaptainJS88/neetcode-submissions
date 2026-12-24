class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
       # Sort the numbers
        sorted_nums = sorted(nums)
        result = []

        for idx, num in enumerate(sorted_nums):
            left = idx + 1
            right = len(sorted_nums) - 1

            if sorted_nums[idx] > 0:
                break

            if idx > 0 and sorted_nums[idx] == sorted_nums[idx - 1]:
                continue
            else:
                while left < right:
                    curr_sum = sorted_nums[left] + sorted_nums[right]
                    if curr_sum + sorted_nums[idx] == 0:
                        result.append([sorted_nums[left], sorted_nums[right], sorted_nums[idx]])
                        left += 1
                        right -= 1
                        while left < right and sorted_nums[left] == sorted_nums[left - 1]:
                            left += 1
                    elif curr_sum + sorted_nums[idx] < 0:
                        left += 1
                    else:
                        right -= 1
        return result



        