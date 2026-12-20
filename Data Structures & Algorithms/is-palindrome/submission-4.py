class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        s=s.replace(" ","")
        s=s.lower()
        s=re.sub(r'[^a-zA-Z0-9]',"",s)
        result=False
        j=len(s)
        i=0
        if j==0 or j==1:
            return True
        j-=1
        while i<j:
            if s[i]==s[j]:
                i+=1
                j-=1
                result=True
            else:
                result=False
                break
        return result or False
        

        