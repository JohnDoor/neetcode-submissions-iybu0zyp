class Solution:
    def mySqrt(self, x: int) -> int:
        condition = True
        #I go from 0 to x//2
        l, r = 0, x
        while l<=r:
            intero = l + (r-l)//2
            intero_1 = intero + 1
            if  intero*intero <=x  and intero_1*intero_1 > x:
                return intero
            if intero*intero < x:
                l = intero+1
            elif intero*intero > x:
                r = intero-1
        return -1
            
