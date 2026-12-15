class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        s=[]
        for i in tokens:
            if i not in ["+","-","*","/"]:
                s.append(int(i))
            else:
                r=s.pop()
                l=s.pop()
                if i=="+":
                    s.append(r+l)
                elif i=="-":
                    s.append(l-r)
                elif i=="*":
                    s.append(l*r)
                elif i=="/":
                    s.append(int(l/r))
        return s.pop()