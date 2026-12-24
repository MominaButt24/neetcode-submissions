class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        
        def heapify(n: int, root: int):
            
            while True:
                largest = root
                left = 2*root + 1
                right = 2*root + 2

                if left < n and nums[left] > nums[largest]:
                    largest = left
                if right < n and nums[right] > nums[largest]:
                    largest = right
                
                if largest == root:
                    break
                
                nums[largest], nums[root] =  nums[root],  nums[largest]
                root = largest
            
        n = len(nums)
        for i in range(n // 2 -1, -1, -1):
            heapify(n, i)

        for i in range(n - 1, 0, -1):
            nums[i], nums[0] =  nums[0],  nums[i]
            heapify(i, 0)

        return nums
