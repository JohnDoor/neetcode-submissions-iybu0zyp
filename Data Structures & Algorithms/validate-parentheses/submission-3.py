class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        hashmap = {')': '(', ']': '[', '}': '{'}

        for c in s:
            if c in hashmap:
                if not stack: #so if the stack is empty
                    return False
                if stack[-1] != hashmap[c]:
                    return False
                stack.pop()
            else:
                stack.append(c)
        return len(stack) == 0