class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0

        p1, p2 = 0, len(heights) - 1

        while p2 > p1:
            area = min(heights[p1], heights[p2]) * (p2 - p1)
            if area > res:
                res = area
            
            if heights[p1] == heights[p2]:
                while p2 > p1 and heights[p1] == heights[p1 + 1]:
                    p1 += 1
                while p2 > p1 and heights[p2] == heights[p2 - 1]:
                    p2 -= 1
            
            else:
                min_pointer = p1 if heights[p1] < heights[p2] else p2
                if min_pointer == p1:
                    p1 += 1
                    continue
                elif min_pointer == p2:
                    p2 -= 1
                    continue
            
            p1 += 1
            p2 -= 1
        
        return res
            


