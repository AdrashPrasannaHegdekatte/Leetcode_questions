class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        pre=0
        n=len(nums)
        s=sum(nums)
        prev=float("inf")
        ind=0
        for  i in range(n):
            pre+=nums[i]
            avg1=pre//(i+1)
            if i==n-1:
                avg2=0
            else:  
                avg2=(s-pre)//(n-i-1)
            curr=abs(avg1-avg2)
            if curr<prev:
                prev=curr
                ind=i
        return ind


        
        