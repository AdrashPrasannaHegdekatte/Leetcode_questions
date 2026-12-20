class Solution(object):
    def updateMatrix(self, mat):
        from collections import deque
        """
        :type mat: List[List[int]]
        :rtype: List[List[int]]
        """
        m,n=len(mat),len(mat[0])
        dist=[[-1]*n for _ in range(m)]

        q=deque()

        for i in range(m):
            for j in range(n):
                if mat[i][j]==0:
                    dist[i][j]=0
                    q.append((i,j))
        directions=[(0,1),(0,-1),(-1,0),(1,0)]

        while q:
            r,c=q.popleft()
            for dr,dc in directions:
                nr=dr+r
                nc=dc+c

                if 0<=nr<m and 0<=nc<n and dist[nr][nc]==-1:
                    dist[nr][nc]=dist[r][c]+1
                    q.append((nr,nc))
        return dist



        