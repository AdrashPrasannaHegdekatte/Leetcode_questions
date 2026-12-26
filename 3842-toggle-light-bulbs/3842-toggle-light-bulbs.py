class Solution(object):
    def toggleLightBulbs(self, bulbs):
        from collections import Counter
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        freq=Counter(bulbs)
        ans=[]
        for key,val in freq.items():
            if val%2==1:
                ans.append(key)
        ans.sort()
        return ans