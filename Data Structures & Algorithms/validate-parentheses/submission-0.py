class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            if char == "[":
                stack.append("]")
            elif char == "{":
                stack.append("}")
            elif char == "(":
               stack.append(")")

            else:
                if not stack:
                    return False
                    
                if char == stack.pop():
                    continue
                return False
        
        if not stack:
            return True
        return False
        