class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for word in strs:
            encoded += f"{len(word)}#{word}"
        return encoded


    def decode(self, s: str) -> List[str]:
        original = []
        i = 0

        while i < len(s):
            index = s.find("#", i)

            length = int(s[i:index])
            start = index + 1
            end = start + length 

            word = s[start:end]
            original.append(word)

            i = end
        
        return original
