class Solution:
    def isPalindrome(self, s: str) -> bool:
        f_i = 0
        b_i = len(s) - 1

        while b_i > f_i:
            while f_i < b_i and not s[f_i].isalnum():
                f_i += 1

            while f_i < b_i and not s[b_i].isalnum():
                b_i -= 1

            if b_i <= f_i:
                return True
           
            if s[f_i].lower() != s[b_i].lower():
                return False
            
            f_i += 1
            b_i -= 1
        
        return True
        