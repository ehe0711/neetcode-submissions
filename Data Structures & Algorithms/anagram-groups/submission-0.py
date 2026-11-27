class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {}
        for word in strs:
            alphabetical = "".join(sorted(word))
            if alphabetical not in dic:
                dic[alphabetical] = [word]
            else:
                dic[alphabetical].append(word)
        
        return list(dic.values())




        