class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        
        maxCount = 0
        majEle = nums[0]
        for key in freq:
            if maxCount < freq[key]:
                maxCount = freq[key]
                majEle = key
        
        return majEle
