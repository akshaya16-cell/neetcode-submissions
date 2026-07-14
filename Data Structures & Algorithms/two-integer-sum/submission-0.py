class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        self={}
        for  i in range(len(nums)):
            need=target -nums[i]
            if need in self:
                return[self[need],i]
            self[nums[i]]=i
