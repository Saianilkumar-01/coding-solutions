class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        
        result = []
        count = 0

        for x in s:

            if x == "(":
                if count > 0:
                    result.append(x)
                count += 1
            else:
                count -= 1

                if count > 0:
                    result.append(x)
        return "".join(result)