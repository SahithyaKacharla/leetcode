class Solution:
    def reverse(self, x: int) -> int:
        fr = 0
        r = ""
        if x > 0:
            r = str(x)[::-1]
            if len(r) < 10 or (len(r) == 10 and r <= "2147483647"):
                fr = int(r)
        elif x < 0:
            x = -x
            r = str(x)[::-1]
            if len(r) < 10 or (len(r) == 10 and r <= "2147483648"):
                fr = -int(r)

        return fr