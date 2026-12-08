class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {"+": 1, "-": 2, "*": 3, "/": 4}

        for i in tokens:
            if i in operators:
                a = stack.pop()
                b = stack.pop()
                if i == "+":
                    res = (b + a)
                elif i == "-":
                    res = (b - a)
                elif i == "*":
                    res = (b * a)
                elif i == "/":
                    res = int(b / a)
                stack.append(res)
            else:
                stack.append(int(i))

        return stack.pop()
