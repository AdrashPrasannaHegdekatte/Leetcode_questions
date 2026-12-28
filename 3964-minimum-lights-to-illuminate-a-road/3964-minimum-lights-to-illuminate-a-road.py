class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n=len(lights)
        diff=[0]*(n+1)

        for i in range(n):
            v=lights[i]
            if v>0:
                diff[max(0,i-v)]+=1
                diff[min(n,i+v+1)]-=1
        for i in range(1,n):
            diff[i]=diff[i-1]+diff[i]
        ans=0
        i=0
        while(i<n):
            if diff[i]==0:
                ans+=1
                i+=3
            else:
                i+=1
        return ans
        

        
