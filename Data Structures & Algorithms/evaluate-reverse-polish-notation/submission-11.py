class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in tokens:
            if i in "+-*/":
                right = stack.pop()
                left = stack.pop()

                if i == "+":
                    stack.append(left+right)
                if i == "-":
                    stack.append(left-right)
                if i == "*":
                    stack.append(left*right)
                if i == "/":
                    stack.append(int(float(left) / float(right)))
            else:
                stack.append(int(i))
        
        return stack[0]
                