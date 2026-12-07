
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        back = 0
        front = 0
        seen = set()

        while front < len(s):
            if s[front] not in seen:
                seen.add(s[front])
                front += 1
            else:
                current_len = front - back 
                longest = max(longest, current_len)
                while s[front] in seen:
                    seen.remove(s[back])
                    back += 1
            
        current_len = front - back 
        longest = max(longest, current_len)
        return longest





        