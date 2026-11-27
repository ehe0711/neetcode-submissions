class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)
        
        freq = defaultdict(list)
        for num, count in count.items():
            freq[count].append(num)
        
        res = []
        for i in range(len(nums), 0, -1):
            for num in freq.get(i, []):
                res.append(num)
                if len(res) == k:
                    return res
           

        
        


        