class Solution(object):
    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        ret = []
        self.dp(candidates, target, [], ret)
        return ret

    # Dynamic programming base case
    # Base cases:
    # Target = 0, append ret then retrun
    # Target < 0 return, failed/exceeded target
    # Else continue, remove first element
    def dp(self, nums, target, path, ret):
        if target == 0:
            ret.append(path)
            return
        
        if target < 0:
            return
        
        # Remove largest candidate
        for i in range(len(nums)):
            self.dp(nums[i:], target - nums[i], path + [nums[i]],ret)
