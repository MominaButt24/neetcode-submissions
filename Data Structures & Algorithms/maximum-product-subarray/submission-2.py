class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        res = nums[0]
        curMax, curMin = 1, 1

        for n in nums:
            #product *= n
            #if product < 0:
            #    product = 1
            #else:
            #    maxProduct = max(maxProduct, product )
            #maxProduct = max(product, maxProduct, minProduct)
            temp = curMin * n
            curMin = min(n, curMax*n, curMin*n)
            curMax = max(n, curMax*n, temp)

            res = max(res, curMax)
       
        return res
