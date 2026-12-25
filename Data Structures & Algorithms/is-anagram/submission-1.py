class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashing = {}

        for c in s:
            hashing[c] = hashing.get(c,0) + 1
        
        for c in t:
            if c in hashing.keys() and hashing[c] > 0:
                hashing[c] -=1
            else: 
                return False
        for k,v in hashing.items():
            if v > 0:
                return False
        return True 
        