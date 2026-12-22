class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []

        for s in strs:
            res.append(f"{len(s)}#{s}")
        
        encoded_string = "".join(res)
        print("encoded_string : ", encoded_string)

        return encoded_string

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            print(length, "length")
            start = j + 1
            end = start + length
            res.append(s[start:end])

            i = end
        
        return res
            

        
        

        
