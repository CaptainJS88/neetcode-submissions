class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        desc_array = sorted(stones, reverse = True)
        print(desc_array, desc_array)

        while len(desc_array) > 1:
            if len(desc_array) == 2:
                return abs(desc_array[1] - desc_array[0])
            if len(desc_array) == 0:
                return 0

            # get first 2 elements from desc array
            smash = abs(desc_array[1] - desc_array[0])
            del desc_array[:2]

            if smash > 0:
                desc_array.append(smash)
                desc_array = sorted(desc_array, reverse = True)
            else:
                continue
        print(desc_array, "hemlo")
        return desc_array[0]


        