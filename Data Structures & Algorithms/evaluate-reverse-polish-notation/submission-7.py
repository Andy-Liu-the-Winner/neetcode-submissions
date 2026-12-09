class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens) == 1:
            return int(tokens[0])
        s = []
        ops = "+-*/"
        def calculate(op, a, b):
            a, b = int(a), int(b)
            if op == "+":
                return a + b
            elif op == "-":
                return a - b
            elif op == "*":
                return a * b
            elif op == "/":
                return int(a / b)
        for e in tokens:
            if not s:
                s.append(e)
            elif e in ops:
                b = s.pop()
                a = s.pop()
                s.append(calculate(e, a, b))
            else:
                s.append(e)
        return s[-1]