class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        array_dict = {}

        for string in strs:
           key = tuple(sorted(string))

           if key not in array_dict:
            array_dict[key] = []
           
           array_dict[key].append(string)

        return list(array_dict.values())