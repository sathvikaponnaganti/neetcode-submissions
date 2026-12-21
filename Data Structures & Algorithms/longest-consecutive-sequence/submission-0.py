class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n=len(nums)
        if n==0:
            return 0
        longest=1
        s=set(nums)
        for i in nums:
            if (i-1) not in s:
                x=i
                cnt=1
                while (x+1) in s:
                    x+=1
                    cnt+=1
                longest=max(longest,cnt)
        return longest