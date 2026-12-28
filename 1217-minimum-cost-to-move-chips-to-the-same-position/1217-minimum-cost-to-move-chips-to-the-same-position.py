class Solution(object):
    def minCostToMoveChips(self, position):
        """
        :type position: List[int]
        :rtype: int
        """
        e,o=0,0
        for p in position:
            if p%2==0:
                e+=1
            else:
                o+=1
        return min(e,o)