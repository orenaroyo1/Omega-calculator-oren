from Operators import Operators
class Negation(Operators):
    # The operator's features
    operator = "~"  # operator sign
    priority = 7  # prioritization
    # It doesn't matter where it is located, because it must be among the oprots.
    Place = -1

    def __init__(self):
        super().__init__(self.operator, self.priority, self.Place)

    
    #The method replaces the special negation operator with a standard minus for calculation purposes
    def Do(self, equation):
        operator_index = equation.find(self.operator)
        
        if operator_index == -1:
            return equation

        if operator_index == (len(equation) - 1):
            return "Error: Missing operand after negation (~)"
        elif not (equation[operator_index + 1].isdigit() or equation[operator_index + 1] == '-'):
            return "Error: Negation (~) must be followed by a number or minus"
        elif operator_index > 0 and equation[operator_index - 1] not in self.middle_ops:
            return "Error: Negation (~) must follow an operator or be at the start"

        return equation[:operator_index] + "-" + equation[operator_index+1:]
