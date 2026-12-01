class Solution:
    def reverse(self, x: int) -> int:
        neg = (x < 0)
        tmp = []
        res = 0
        x = abs(x)
        while x > 0:
            tmp.append(x%10)
            x = x//10
        for i in range(len(tmp)):
            res += tmp[i]*(10**(len(tmp)-(i+1)))
        if res > 2**31 -1 or res < -2**31:
            return 0
        if neg:
            return res*-1
        return res