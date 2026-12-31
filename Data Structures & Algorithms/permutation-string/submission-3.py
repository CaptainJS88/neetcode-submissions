class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_array = list(s1)
        s2_array = list(s2)

        window_length = len(s1)
        left = 0
       
        for left in range(len(s2) - window_length + 1):
            right  = left + window_length
            #print(sorted(s1_array), sorted(s2_array[left:right]), "sorted stuff")
            if sorted(s1_array) == sorted(s2_array[left:right]):
                return True
            else:
                left += 1

        return False



       


        

