class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        s=0
        for l in range(n):
            nmax=float("-inf")
            nmin=float("inf")
            for r in range(l,n):
                nmax=max(nums[r],nmax)
                nmin=min(nums[r],nmin)
                s+=(nmax-nmin)
        return s

          

