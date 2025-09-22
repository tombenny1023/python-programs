class Solution:
    def isValid(self,s:str) ->int:
        digit=anns = 0
        sign=+1
        stack =[]
        for i in s:
            if i.isdigit():
                digit =digit*10+int(i)
        
