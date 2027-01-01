class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0: 
            return 0

        longest_sequence = 1
        recorded_sequences = []

        # sort and remove duplicates
        sorted_array = sorted(set(nums))
        print(sorted_array)

        # find largest sequence 
        for index in range(len(sorted_array) - 1):
            if (sorted_array[index + 1] - sorted_array[index]) == 1:
                longest_sequence += 1
            else:
                recorded_sequences.append(longest_sequence)
                longest_sequence = 1
            
        recorded_sequences.append(longest_sequence)
        
        return max(recorded_sequences)
        
        
        
    
            
       






