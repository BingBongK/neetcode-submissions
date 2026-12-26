class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bigHash = {}

        for i in nums:
            bigHash[i] = bigHash.get(i, 0) + 1
        
        arr = []
        for x, v in bigHash.items():
            arr.append([v, x])
        arr.sort()

        res = []
        while len(res) < k:
            res.append(arr.pop()[1])
            
        
        return res
        