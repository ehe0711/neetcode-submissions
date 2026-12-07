class Solution:
    def minWindow(self, s: str, t: str) -> str:
        left = 0
        needed = 0
        best_l, best_r = 0, 0
        best_size = float("inf")
        
        t_counts = defaultdict(int)
        s_counts = defaultdict(int)

        for c in t:
            t_counts[c] += 1

        for key in t_counts:
            needed += 1

        # main algo
        for right in range(len(s)):
            s_counts[s[right]] += 1

            if s_counts[s[right]] == t_counts[s[right]]:
                needed -= 1
            
            if needed != 0:
                continue
            
            while needed == 0:
                s_counts[s[left]] -= 1
                if s_counts[s[left]] < t_counts[s[left]]:
                    needed += 1
                left += 1

            size = right - (left - 1) + 1

            if size < best_size:
                best_r, best_l = right + 1, left - 1
                best_size = size
                
        if best_size != float("inf"):
            return s[best_l:best_r]
        else:
            return ""
            
            

            

            



        