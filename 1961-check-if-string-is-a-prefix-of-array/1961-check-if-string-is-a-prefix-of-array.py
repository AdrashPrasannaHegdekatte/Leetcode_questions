class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """

        news=""
        k=0
        n=len(words)
        while(k<n):
            news+=words[k]
            k+=1
            if news==s:
                return True
                break
        return False
        