class Solution:
    def validPalindrome(self, s: str) -> bool:
        r = s[::-1]
        if r == s:
            return True

##intersection case with even length
        if len(s)%2 == 0:
            m = len(s) // 2
            h = s[:m] + s[m+1:]
            r = h[::-1]
            if r == h:
                return True

        flag = True
        left = 0
        right = len(s) - 1
        # while left < right:
            
        #     if s[left] != s[right] and flag:
        #        if s[left+1] == s[right]:
        #           s = s[:left] + s[left+1:]
        #           left+=1
        #           flag = False
        #        elif s[left] == s[right-1]:
        #           s = s[:right] + s[right+1:]
        #           right-=1
        #           flag = False
        #        else: 
        #           return False
                  
        #     elif s[left] != s[right]: #atmost 1 char removal allow
        #         return False
        #     else:
        #         left+=1
        #         right-=1

        while left < right:
        
            if s[left] != s[right] :
                sl = s[left+1: right+1]
                sr = s[left: right] 

                return sl[::-1] == sl or sr[::-1] == sr
                
            else:
                left+=1
                right-=1
        return True
                
