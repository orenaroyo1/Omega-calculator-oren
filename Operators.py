from Calculator import Calculator
class Operators(Calculator):  
    
    Precedence_intensity = {1: "", 2: "", 3: "", 4: "", 5: "", 6: "", 7: ""}#Dictionary with prioritization of actions
    ListOperators = ""#List of all actions
    PlaceM = ""#List of operators that come in the middle
    PlaceL = ""#A list of all operators that come to the left of a number.
    PlaceR = ""#A list of all operators that come to the right of a number
    #Constructor action that adds orators to static variables according to its properties
    def __init__(self, operator: str, priority: int, Place: int):
        if operator not in ListOperators:
            ListOperators += operator
            if property in Operators.Precedence_intensity:
                Operators.Precedence_intensity[priority] = Operators.Precedence_intensity[priority] + operator
            else:
                Operators.Precedence_intensity[priority] = operator
            if Place == 1:
                PlaceR +=operator
            elif Place == 0:
                PlaceL +=operator
            elif Place == -1:
                PlaceM +=operator

    #Abstract operation of all operator classes inheriting from this class to perform the operation of the operand
    @abstractmethod
    def Do():
        pass