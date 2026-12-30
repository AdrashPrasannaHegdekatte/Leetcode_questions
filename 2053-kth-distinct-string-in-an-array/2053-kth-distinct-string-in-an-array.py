class Solution(object):
    def kthDistinct(self, arr, k):
        from collections import Counter
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        freq=Counter(arr)
        for key in arr:
            if freq[key]==1:
                k-=1
                if k==0:return key
        return ""