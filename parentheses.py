
from Operators import Operators
from Operators import Operators
# A class that inherits from Operators for parenthetical operations to perform its own parenthetical operator operation.

class Parentheses(Operators):
    # The operator's features
    operator = "("  # operator sign
    priority = 8  # prioritization
    # It doesn't matter where it is located, because it must be among the oprots.
    Place = 555

    def __init__(self):
        super().__init__(self.operator, self.priority, self.Place)

    def Do(self, equation, calculator_instance):
        if equation.find("(") == -1 and equation.find(")") == -1:
            return equation
        countB = 0  # Count how many times there were parentheses to know if there is a pair of parentheses
        countE = 0  # Count how many times there were parentheses to know if there is a pair of parentheses
        Splace = 0  # Takes the starting position of the parenthetical expression
        Eplace = 0  # Takes the final position of the parenthetical expression.

        # A function that accepts a mathematical expression or equation and returns the equation or expression with the answer to the first parentheses in place.
        # Returns an error if an invalid expression is received.
        for x in range(len(equation)):
            if equation[x] == "(":
                if countB == 0:
                    Splace = x
                countB += 1
            elif equation[x] == ")":
                if countB == 0:
                    return "Error: No matching opening and closing parentheses"
                Eplace = x
                countE += 1
                if countB == countE:
                    if (Splace != 0 and equation[Splace-1] not in (super().left_side_ops + super().middle_ops)) or ((Eplace < (len(equation)-1)) and ((equation[Eplace+1]) not in (super().middle_ops + super().right_side_ops))):
                        return "Error: No arithmetic operation after the parentheses "
                    elif Splace == Eplace-1:
                        return "Error: There are parentheses without an expression or value inside."
                    else:
                        return equation[0:Splace] + str(calculator_instance.solve(equation[Splace+1:Eplace])) + equation[(Eplace+1):]
        if countB == 0:
            return equation
        else:
            return "Error: No matching opening and closing parentheses"
