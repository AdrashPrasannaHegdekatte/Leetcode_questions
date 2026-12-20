class Solution(object):
    def sumSubarrayMins(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        n=len(arr)
        mod=10**9+7
        ans=0
        def pse(arr):
            n=len(arr)
            s=[]
            pse=[-1]*n
            for i in range(n):
                while(len(s)>0 and arr[s[-1]]>=arr[i]):
                    s.pop()
                if s:
                    pse[i]=s[-1]
                s.append(i)
            return pse

        def nse(arr):
            n=len(arr)
            s=[]
            nse=[n]*n
            for i in range(n-1,-1,-1):
                while(len(s)>0 and arr[s[-1]]>arr[i]):
                    s.pop()
                if s:
                    nse[i]=s[-1]
                s.append(i)
            return nse
        
        pse=pse(arr)
        nse=nse(arr)

        for i in range(n):
            l=i-pse[i]
            r=nse[i]-i
            ans+=l*r*arr[i]
        return ans%mod

        
        