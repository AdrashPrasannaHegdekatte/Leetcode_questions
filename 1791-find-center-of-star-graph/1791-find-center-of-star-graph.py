class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        n=len(edges)
        freq=dict()
        for a,b in edges:
            if a in freq:
                freq[a]+=1
            else:
                freq[a]=1
            if b in freq:
                freq[b]+=1
            else:
                freq[b]=1
        for key,val in freq.items():
            if val>=n:
                return key