class Solution:
    def isPalindrome(self, s: str) -> bool:
        string_array = []
        for char in s:
            if char != ' ' and char.isalnum():
                string_array.append(char.lower())
        
        return string_array == string_array[::-1]

