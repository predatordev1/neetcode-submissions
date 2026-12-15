class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        output = []
        match_target = []
        for i in range (0,len(nums)):
            match_target.append(i)
            for j in range(i +1 , len(nums)):
                if target == nums[i] + nums[j]:
                    match_target.append(j)
                    return match_target
            match_target = []
         
        