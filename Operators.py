import Calculator
from abc import ABC, abstractmethod
#from Calculator import Calculator
class Operators(ABC):

    # Dictionary with prioritization of actions
    Precedence_intensity = {1: "", 2: "", 3: "--", 4: "", 5: "", 6: "", 7: ""}
    ListOperators = ")"  # List of all actions
    middle_ops = ""  # List of operators that come in the middle
    left_side_ops = ""  # A list of all operators that come to the left of a number.
    right_side_ops = ""  # A list of all operators that come to the right of a number
    Nums = "0123456789"
    # Constructor action that adds orators to static variables according to its properties

    def __init__(self, operator: str, priority: int, Place: int):
        Operators.ListOperators += operator
        if priority in Operators.Precedence_intensity:
            Operators.Precedence_intensity[priority] = Operators.Precedence_intensity[priority] + operator
        else:
            Operators.Precedence_intensity[priority] = operator

        if Place == 1:
            Operators.left_side_ops += operator
        elif Place == 0:
            Operators.middle_ops += operator
        elif Place == -1:
            Operators.left_side_ops += operator
    @staticmethod
    def get_ListOperators():
        return Operators.ListOperators

    @staticmethod
    def get_Precedence_intensity():
        return Operators.Precedence_intensity
    # Abstract operation of all operator classes inheriting from this class to perform the operation of the operand
    @abstractmethod
    def Do(self, equation):
        pass

    def simplify_minuses(self, equation, index_in_number):
        x = index_in_number
        while x >= 0 and (equation[x].isdigit() or equation[x] == "."):
            x -= 1
        number_start_index = x + 1
        minus_count = 0
        y = x
        while y >= 0 and equation[y] == '-':
            minus_count += 1
            y -= 1
        if minus_count < 2:
            return equation
        replacement = ""
        
        if y >= 0 and equation[y] in self.middle_ops:
            if minus_count % 2 == 0:
                replacement = ""   
            else:
                replacement = "-"  
        else:
            
            if minus_count % 2 == 0:
                replacement = "--" 
            else:
                replacement = "-"  
        return equation[0:y+1] + replacement + equation[number_start_index:]