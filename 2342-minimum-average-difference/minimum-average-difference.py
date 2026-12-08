class Solution:
    def minimumAverageDifference(self, nums):
        n = len(nums)
        total = sum(nums)
        left = 0
        best = float('inf')
        ans = 0
        for i in range(n):
            left += nums[i]
            a = left // (i + 1)
            b = (total - left) // (n - i - 1) if i < n - 1 else 0
            d = abs(a - b)
            if d < best:
                best = d
                ans = i
        return ans