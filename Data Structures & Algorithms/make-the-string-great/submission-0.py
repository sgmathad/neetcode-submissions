class Solution:
    def makeGood(self, s: str) -> str:
        stack = []

        for char in s:
            if stack:
                top_ord = ord(stack[-1])
                if (top_ord == ord(char) + 32 or top_ord == ord(char) - 32):
                    stack.pop()
                    continue
            
            stack.append(char)
    

        return ''.join(stack)
