class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = defaultdict(int)
        for num in nums:
            dic[num] += 1

        sorted_list = sorted(set(nums), key=lambda x: dic[x], reverse=True)
        lst = [sorted_list[i] for i in range(k)]
        return lst

        