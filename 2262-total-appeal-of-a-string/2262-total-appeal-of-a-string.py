class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        n=len(s)
        last=[-1]*26

        ans,curr=0,0

        for i in range(n):
            ind=ord(s[i])-97
            curr+=i-last[ind]
            ans+=curr
            last[ind]=i
        return ans