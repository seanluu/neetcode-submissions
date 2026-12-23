class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []

        # map every closed bracket to an open one
        closeToOpen = { ']' : '[', '}' : '{', ')' : '('}

        # iterate through every character in the string s
        for c in s:
            # if our current char can be found in closeToOpen (one of the closed brackets)
            if c in closeToOpen:
                # if top of stack is the opener for this closer
                if stack and stack[-1] == closeToOpen[c]:
                    stack.pop() # pop since we can match
                else:
                    return False # return False since we know it is a mismatch/can't be paired
            else:
                stack.append(c) # it's an open bracket, add it to the stack to be paired later on
        return True if not stack else False

        # tc: O(n), each char is visited once, with one push or pop per char
        # sc: O(n), the stack can hold all n chars (like "(((("), the hashmap is O(1) since it's always 3 entries