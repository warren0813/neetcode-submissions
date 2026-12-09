class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        for i in range(len(nums) - 1):
        
            left = i
            right = len(nums)-1


            while left < right:
                if nums[left] + nums[right] == target :
                    return [left, right]
                else: 
                    right = right -1
        
