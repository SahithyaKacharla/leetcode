class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last={}
        left=0
        ans=0
        for i in range(len(s)):
            ch=s[i]
            if ch in last and last[ch]>=left:
                left=last[ch]+1
            last[ch]=i
            ans=max(ans,i-left+1)
        return ans