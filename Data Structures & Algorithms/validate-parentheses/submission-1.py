class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeToOpenPairs = {')': '(', '}': '{', ']': '['}

        for char in s:
            # if our character an opening bracket, add it to our stack
            if char in closeToOpenPairs.values():
                stack.append(char)
            
            # else, we have a closing bracket
            else:
                if not stack or stack.pop() != closeToOpenPairs[char]:
                    return False
        
        return len(stack) == 0