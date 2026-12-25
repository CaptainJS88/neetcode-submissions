class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        uniques = set()
        left = 0
        res = 0
        for right in range(len(s)):
            while s[right] in uniques:
                uniques.remove(s[left])
                left += 1
            
            uniques.add(s[right])
            res = max(res, right - left + 1)
        
        return res

        

