class Solution:
    def longestPalindrome(self, s: str) -> str:
        r=""
        for i in range(len(s)):
            for l,p in [(i,i),(i,i+1)]:
                while l>=0 and p<len(s) and s[l]==s[p]:
                    if p-l+1>len(r):
                        r=s[l:p+1]
                    l-=1
                    p+=1
        return r 