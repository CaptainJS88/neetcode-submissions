class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if k > len(nums):
            return "Error, K must be less than or equal than size of array"
     # Naive approach is to use a map - and for each element, we would have a
     # counter that increments itself whenever that number is encountered. 

        number_map = {}

        for num in nums:
            if num not in number_map:
                number_map[num] = 1
            else:
                number_map[num] = number_map[num] + 1

     # Then, we need to sort the map based on element frequency and then extract
     # the top k elements. 

        sorted_map = (sorted(number_map.items(), key = lambda item: item[1], reverse = True)) 

        top_k_elements = []

        for i in range(k):
            top_k_elements.append(sorted_map[i][0])
        
        return top_k_elements