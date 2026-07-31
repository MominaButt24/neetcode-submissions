class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        l = 0 
        h = len(nums) - 1
        m = 0
        while m <= h:
            if nums[m] < 1:
                nums[m], nums[l] = nums[l], nums[m]
                l += 1
            elif nums[m] > 1:
                nums[m], nums[h] = nums[h], nums[m]
                h -= 1
                m -= 1
            m += 1
    
        