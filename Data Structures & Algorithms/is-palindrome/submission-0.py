class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_char = "".join(c.lower() for c in s if c.isascii() and c.isalnum())
        backwards = "".join(s[i].lower() for i in range(len(s)-1,-1,-1) if s[i].isascii() and s[i].isalnum())
            
        if s_char == backwards:
            return True
        return False
        