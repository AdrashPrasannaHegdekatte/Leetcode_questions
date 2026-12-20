class Solution(object):
    def highestPeak(self, isWater):
        from collections import deque
        """
        :type isWater: List[List[int]]
        :rtype: List[List[int]]
        """
        m,n=len(isWater),len(isWater[0])

        dist=[[-1]*n for _ in range(m)]

        q=deque()

        for i in range(m):
            for j in range(n):
                if isWater[i][j]==1:
                    dist[i][j]=0
                    q.append((i,j))
        directions=[(-1,0),(0,-1),(1,0),(0,1)]
        while q:
            r,c=q.popleft()
            for dr,dc in directions:
                nr=dr+r
                nc=dc+c

                if 0<=nr<m and 0<=nc<n and dist[nr][nc]==-1:
                    dist[nr][nc]=dist[r][c]+1
                    q.append((nr,nc))
        return dist