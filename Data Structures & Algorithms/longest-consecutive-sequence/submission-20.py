class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        _set = set()
        res = 0

        for n in nums:
            _set.add(n)
        
        for n in _set:
            if n-1 not in _set:
                freq = 0
                while n+freq in _set:
                    freq+=1
                res = max(res,freq)        
        return res
