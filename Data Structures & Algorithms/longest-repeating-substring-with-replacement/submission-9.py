class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        longest = 0
        left = 0
        maxFreq = 0

        for right in range(len(s)):
                char = s[right]
                counts[char] = counts.get(char, 0) + 1

                maxFreq = max(maxFreq, counts[char])

                while (right - left + 1) - maxFreq > k:
                    counts[s[left]] -= 1
                    left += 1
                
                current = right - left + 1
                longest = max(current, longest)
        
        return longest
                

                



