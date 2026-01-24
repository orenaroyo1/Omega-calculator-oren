
from Operators import Operators
class Minus(Operators):
    # The operator's features
    operator = "-"  # operator sign
    priority = 1  # prioritization
    # It doesn't matter where it is located, because it must be among the oprots.
    Place = 0

    def __init__(self):
        super().__init__(self.operator, self.priority, self.Place)

        # Helper method to calculate Minus
    def calculate_Minus(self, n1, n2):
        return float(n1)-float(n2)

    def is_single_negative(self, equation):
        if len(equation) > 1 and equation[0] == '-':
            try:
                float(equation[1:])
                return True
            except ValueError:
                return False
        return False
    # Validates syntax, simplifies minuses, calculates the Minus, and updates the equation.    def Do(self, equation):
    def Do(self, equation): 
        if(self.is_single_negative(equation)):
            print(equation)
            return ""

        op = self.operator
        start_check = 0 
        if(equation.find(op) ==0 ):
            start_check =1
        operator_index = equation[start_check:].find(op)
        if operator_index == -1 or (operator_index == 0 and equation[1].isdigit()):
            return equation
        if operator_index == len(equation) - 1:
            return f"Error: Operator ({op}) must be followed by a number"
            
        right_char = equation[operator_index + 1]
        if not (right_char.isdigit() or right_char == '-'):
             return f"Error: Operator ({op}) must be followed by a number or minus"

        if operator_index == 0:
             return f"Error: Operator ({op}) cannot be at the start"
             
        left_char = equation[operator_index - 1]
        if not (left_char.isdigit()): 
             return f"Error: Operator ({op}) must be preceded by a number"

        if equation[operator_index + 1] == '-':
            temp_idx = operator_index + 1
            while temp_idx < len(equation) and equation[temp_idx] == '-':
                temp_idx += 1
            
            if temp_idx < len(equation) and (equation[temp_idx].isdigit()):
                equation = super().simplify_minuses(equation, temp_idx)
                operator_index = equation[start_check:].find(op)
            else:
                return "Error: Expected a valid number after the operator." # לשים שגיאה שאין מספר תקין בהכל 

        x = operator_index - 1
        while x >= 0 and (equation[x].isdigit() or equation[x] == '.'):
            x -= 1
        
        if x >= 0 and equation[x] == '-':
            equation = super().simplify_minuses(equation, x + 1)
            operator_index = equation[start_check:].find(op)

        end_left_num = operator_index 
        x = operator_index - 1
        while x >= 0 and (equation[x].isdigit() or equation[x] == '.'):
            x -= 1
        
        start_replace_index = x + 1 
        num1_str = equation[start_replace_index : end_left_num]
        num1 = float(num1_str)
        
        minus_count = 0
        temp_x = x
        while temp_x >= 0 and equation[temp_x] == '-':
            minus_count += 1
            temp_x -= 1
            
        has_operator_before = False
        if (temp_x == -1) or (temp_x >= 0 and equation[temp_x] in super().middle_ops):
            has_operator_before = True

        if minus_count == 0:
            pass 
            
        elif minus_count == 1:
            if has_operator_before:
                num1 = -num1
                start_replace_index = x 
            else:
                
                start_replace_index = x + 1 
            
        elif minus_count >= 2:
            num1 = -num1
            start_replace_index = x 

        y = operator_index + 1
        is_num2_negative = False
        while y < len(equation) and equation[y] == '-':
            is_num2_negative = not is_num2_negative
            y += 1
            
        start_right_num = y
        while y < len(equation) and (equation[y].isdigit() or equation[y] == '.'):
            y += 1
        
        end_replace_index = y
        num2_str = equation[start_right_num : end_replace_index]
        num2 = float(num2_str)
        
        if is_num2_negative:
            num2 = -num2

        avg_result = self.calculate_Minus(num1, num2)
        
        result_str = str(avg_result)
        if result_str.endswith(".0"):
             result_str = result_str[:-2]

        return equation[:start_replace_index] + result_str + equation[end_replace_index:]