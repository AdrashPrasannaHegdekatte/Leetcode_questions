class Solution(object):
    def arrayChange(self, nums, operations):
        from collections import defaultdict
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        m=dict()
        n=len(nums)

        for i in range(n):
            m[nums[i]]=i
        for key,value in operations:
            ind=m.pop(key)
            nums[ind]=value
            m[value]=ind
        return nums
        