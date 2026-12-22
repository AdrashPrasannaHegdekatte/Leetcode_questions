class Solution(object):
    def minDeletion(self, s, k):
        from collections import Counter
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq=Counter(s)
        l=list(freq.items())
        l.sort(key=lambda x:x[1])

        n=len(l)
        if n<=k:return 0
        ans=0
        for i in range(n-k):
            ans+=l[i][1]
        return ans