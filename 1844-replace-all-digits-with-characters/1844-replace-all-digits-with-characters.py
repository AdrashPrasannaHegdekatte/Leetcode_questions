class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        ans=[s[0]]
        n=len(s)
        
        for i in range(1,n):
            if i%2==1:
                new_c=chr(int(s[i])+ord(s[i-1]))
                ans.append(new_c)
            else:
                ans.append(s[i])
        return "".join(ans)
