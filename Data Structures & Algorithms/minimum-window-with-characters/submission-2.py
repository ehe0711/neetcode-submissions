class Solution:
    def minWindow(self, s: str, t: str) -> str:
        string_dict = defaultdict(int)
        substring_dict = defaultdict(int)
        left = 0
        
        current_size = float("inf")
        best_left, best_right = 0,0 

        # Initialize counts of substring_dict
        for letter in t:
            substring_dict[letter] += 1
        
        for right in range(len(s)):
            string_dict[s[right]] += 1
            if not all(string_dict[k] >= v for k, v in substring_dict.items()):
                continue
            
            while all(string_dict[k] >= v for k, v in substring_dict.items()):
                string_dict[s[left]] -= 1
                left += 1
            

            size = (right) - (left - 1) + 1
            if size < current_size:
                best_left, best_right = left - 1, right + 1
                print(best_left, best_right)
                current_size = size
        
        if current_size != float("inf"):
            res = s[best_left : best_right]
        else:
            res = ""
        
        return res
            

        