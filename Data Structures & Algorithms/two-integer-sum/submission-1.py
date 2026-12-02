class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash={}
        for i in range(len(nums)):
            a=nums[i]
            rem=target-a
            if rem in hash:
                return [hash[rem],i]
            hash[a]=i
        return [-1,-1]