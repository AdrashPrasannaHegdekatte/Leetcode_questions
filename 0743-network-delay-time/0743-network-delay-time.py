class Solution(object):
    def networkDelayTime(self, times, n, k):
        """
        :type times: List[List[int]]
        :type n: int
        :type k: int
        :rtype: int
        """
        import heapq
        adjl=[]
        for i in range(n+1):
            adjl.append([])
        for u,v,w in times:
            adjl[u].append([v,w])

        dist=[float("inf")]*(n+1)
        dist[k]=0

        heap=[(0,k)]

        while heap:
            d,node=heapq.heappop(heap)

            if d>dist[node]:continue

            for nei,wt in adjl[node]:
                newd=d+wt

                if newd<dist[nei]:
                    dist[nei]=newd
                    heapq.heappush(heap,(newd,nei))
        ans=max(dist[1:])

        return ans if ans!=float("inf") else -1

        
        