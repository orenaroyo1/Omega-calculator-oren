from Operators import Operators
class DigitSum(Operators):
    # The operator's features
    operator = "#"  # operator sign
    priority = 7  # prioritization
    # It doesn't matter where it is located, because it must be among the oprots.
    Place = 1

    def __init__(self):
        super().__init__(self.operator, self.priority, self.Place)

    
    # A function that performs the arithmetic operation of the assembly

    def DigitSum(self, num):
        str_num = str(num)
        total = 0
        
        for char in str_num:
            if char.isdigit():
                total += int(char)
                
        return total

    def get_factorial(self, number):
        n = int(number)
        if n == 0 or n == 1:
            return 1
        result = 1
        for i in range(2, n + 1):
            result *= i

        return result+""
    #A function that accepts a mathematical expression and processes it and checks for errors in the expression.
    def Do(self, equation):
        operator_index = equation.find("#")
        if operator_index == -1:
            return equation
        if operator_index == 0 or not equation[operator_index - 1].isdigit():
            return "The factorial operator (#) must be preceded by a number"
        elif operator_index != len(equation)-1 and equation[operator_index+1] not in (self.middle_ops + self.right_side_ops):
            return "Error: Expected an operator after factorial"
        x = operator_index-1
        factorial_operand = ""
        while (x >= 0 and (equation[x].isdigit() or equation[x] == ".")):
            factorial_operand = equation[x] + factorial_operand
            x -= 1
        x += 1
        if x < 0 and equation[x-1] not in (super().middle_ops + super().left_side_ops):
            return "Error: Missing operator before the number"
        return equation[0:x] + str(self.DigitSum(factorial_operand)) + equation[operator_index+1:]
