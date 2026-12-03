class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        _map = {}

        for n in nums:
            _map[n] = 1 + _map.get(n,0)

        _list = []
        for num in _map.keys():
            heapq.heappush(_list, (_map[num], num))
            if len(_list) > k:
                heapq.heappop(_list)
        
        res = []
        for i in range(k):
            res.append(heapq.heappop(_list)[1])
        
        return res