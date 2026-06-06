class Parentheses:

    def isValid(self, s: str) -> bool:
        stack = []
        parenth = {")": "(", "}": "{", "]": "["}
        ## iterate over string characters
        for val in s:
            # check if value is in  dict
            if val in parenth:
                # if stack is not empty and has value ...implies valid value
                if stack and stack[-1] == parenth[val]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(val)  ## add to stack

        return True if not stack else False
