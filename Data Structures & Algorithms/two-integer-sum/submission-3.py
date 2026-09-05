class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for i in range(len(nums)):
            t = target - nums[i]
            if t in d :
                return [d[t],i]  
            else :
                d[nums[i]] = i
