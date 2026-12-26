class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operands = ['+', '-', '*', '/']

        def performOperation(num1, num2, operand) -> int:
            num1 = int(num1)
            num2 = int(num2)
            match operand: 
                case '+':
                    return num1 + num2
                case '-':
                    return num1 - num2
                case '*':
                    return num1 * num2
                case '/':
                    return int(num1 / num2)


        for token in tokens: 
            if token not in operands:
                stack.append(token)
            else:
                num2 = stack.pop()
                num1 = stack.pop()
                result = performOperation(num1, num2, token)
                stack.append(result)
        
        return int(stack[0])

        