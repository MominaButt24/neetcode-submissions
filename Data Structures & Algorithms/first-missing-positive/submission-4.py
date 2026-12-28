class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        hashArr = {}

        posArr = [x for x in nums if x >= 0]
        if not posArr:
            return 1

        for el in posArr:
            hashArr[el] = hashArr.get(el, 0) + 1

        ls = []
        for key in hashArr:
            ls.append(key)
        
        ls.sort()
        temp = 0

        # if ls[0] == 0:
        #     for i in range(len(ls) - 1):

        #         if ls[i+1] == ls[i] + 1:
        #             continue
        #         else:
        #             return ls[i] + 1

        # elif ls[0] == 1:
        #     for i in range(len(ls) - 1):

        #         if ls[i+1] == ls[i] + 1:
        #             continue
        #         else:
        #             return ls[i] + 1    

        for i in range(len(ls)):
            if ls[i]+1 not in hashArr and ls[0] > 1:
                return 1
            elif ls[i]+1 not in hashArr :
                return ls[i] + 1
            
        
    
        if ls[-1] <= 0:
            return 1
        
        return ls[-1] + 1
         