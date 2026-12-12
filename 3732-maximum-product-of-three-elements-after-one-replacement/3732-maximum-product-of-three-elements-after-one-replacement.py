class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums=list(map(abs,nums))

        nums.sort()

        return nums[-1]*nums[-2]*(10**5)