class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if 'HHH' in 'H'+ hamsters + 'H':
            return -1
        
        ct = hamsters.count('H')
        one = hamsters.count('H.H')
        return ct-one