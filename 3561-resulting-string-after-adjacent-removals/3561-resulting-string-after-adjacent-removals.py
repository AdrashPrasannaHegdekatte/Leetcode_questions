class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        
        st=[]
        for c in s:
            ci = ord(c)-ord('a')
            if not st or ((ci+1)%26!=st[-1] and (ci-1)%26!=st[-1]):
                st.append(ci)
            else:
                st.pop()

        return ''.join(chr(m+ord('a')) for m in st)


        