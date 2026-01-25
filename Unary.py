from pickle import TRUE
from Operators import Operators
class Unary(Operators):
    # The operator's features
    operator = "--"  # operator sign
    priority = 8  # prioritization
    # It doesn't matter where it is located, because it must be among the oprots.
    Place = 0

    def __init__(self):
        super().__init__(self.operator, self.priority, self.Place)

    
    # Validates syntax, simplifies the first consecutive operator sequence based on context, and updates the equation.
    def Do(self, equation):
        op = self.operator
        index = equation.find(op)
        
        if index == -1:
            return equation
            
        count = 0
        i = index
        while i < len(equation) and equation[i] == "-":
            count += 1
            i += 1
        if count < 2:
            return equation
            
        if i >= len(equation):
            return "Error: Invalid format"
        right_char = equation[i]
        if not right_char.isdigit():
             return "Error: Sequence must be followed by a number starting with a digit"# לעשות הודעת שגיאה שחייב מספר אחרי מינוס 
        has_operator_before = True
        is_number_before = True
        if index > 0:
            has_operator_before = False
            is_number_before = False
            left_char = equation[index - 1]
            if left_char in self.middle_ops:
                has_operator_before = True
            elif left_char.isdigit():
                is_number_before = True
        
        if not (has_operator_before or is_number_before):
            return "Error: Sequence must be preceded by a number or an operator"

        replacement = ""

        if has_operator_before:
            if count % 2 == 0:
                replacement = ""
            else:
                replacement = "-"
        else:
            if count % 2 == 0:
                replacement = "+"
            else:
                replacement = "-"
        return equation[:index] + replacement + equation[i:]