class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count={}
        l=0
        maxFreq=0
        ans=0
        for i in range(len(s)):
            count[s[i]]=count.get(s[i],0)+1
            maxFreq=max(maxFreq,count[s[i]])
            
            while (i-l+1)-maxFreq>k:
                count[s[l]]-=1
                l+=1
            ans=max(ans,(i-l+1))
        return ans