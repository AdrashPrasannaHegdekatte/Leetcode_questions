class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        mx=-1
        smx=-1
        for char in s:
            if char.isdigit():
                curr=int(char)
                if curr>smx and curr<mx:
                    smx=curr
                elif curr>mx:
                    smx=mx
                    mx=curr
                
        return -1 if smx==-1 else smx
            
