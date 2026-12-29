class Solution:
    def checkValidString(self, s: str) -> bool:

        star_stack = []
        para_stack = []

        for i , ch in enumerate(s):

            if ch == "(":
                para_stack.append(i)
            elif ch == "*":
                star_stack.append(i)
            else:

                if para_stack:
                    para_stack.pop()
                elif star_stack:
                    star_stack.pop()
                else:
                    return False

        while para_stack and star_stack:

            if para_stack[-1] > star_stack[-1]:
                return False
            
            para_stack.pop()
            star_stack.pop()
        return not para_stack
        