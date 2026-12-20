class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        result=True
        if len(s)==1:
            return False
        for i in range(len(s)):
            if s[i] in "({[":
                stack.append(s[i])
            else:
                if len(stack)==0:
                    return False

                temp=stack.pop()

                if s[i]=="}" and temp=="{":
                    result=result and True
                elif s[i]=="]" and temp=="[":
                    result=result and True
                elif s[i]==")" and temp=="(":
                    result=result and True
                else:
                    result=False
        if len(stack)!=0:
            return False
        return result
        