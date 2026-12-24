class Solution:
    def isValid(self, s: str) -> bool:
       # Use a stack, in our case a list with append/pop. Opening brackets get added
       # to the top of the stack. When we come across a closing bracket, it should match 
       # the most recent open bracket. We can use .pop to get that.

       chars = list(s)
       arr = []

       for char in chars:
         if char in ('(', '[', '{'):
            arr.append(char)
         elif char == ')':
            if not arr or arr.pop() != '(':
                return False
         elif char == ']':
            if not arr or arr.pop() != '[':
                return False
         elif char == '}':
            if not arr or arr.pop() != '{':
                return False
        

       return len(arr) == 0


        