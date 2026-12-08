class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for word in strs:
            counts = [0]*26
            for l in word:
                counts[ord("a") - ord(l)] += 1
            key = ",".join(str(count) for count in counts)
            groups[key].append(word)
        
        return [groups[key] for key in groups]

        