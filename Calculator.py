from Average import Average
from Division import Division
from Exponentiation import Exponentiation
from Factorial import Factorial
from Maximum import Maximum
from Minimum import Minimum
from Minus import Minus
from Modulo import Modulo
from Multiplication import Multiplication
from Negation import Negation
from Operators import Operators
from parentheses import Parentheses
from Plus import Plus
from Unary import Unary
from DigitSum import DigitSum

class Calculator:
    Average = Average()
    Calculator = Calculator()
    Division = Division()
    Exponentiation = Exponentiation()
    Factorial = Factorial()
    Maximum = Maximum()
    Minimum = Minimum()
    Minus = Minus()
    Modulo = Modulo()
    Multiplication = Multiplication()
    Negation = Negation()
    Operators = Operators()
    Parentheses = Parentheses()
    Plus = Plus()
    Unary = Unary()
    ListOperators = Operators.get_ListOperators()
    Precedence_intensity = Operators.get_Precedence_intensity()
    DigitSum = DigitSum()
    def __init__(self):
        pass
    @staticmethod
    def Calculator(self, equation):
        for char in equation:
            if not (char in self.ListOperators or char == '.' or char.isdigit()):
                return "There are invalid characters!  - /n" + equation

        if equation.find("..") != -1:
            return "There are invalid characters!"

        equation = equation.replace(" ", "")

        for x in range(1,9):
            for char in equation:
                if char in self.Precedence_intensity[x]:
                    if x == 8:
                        equation = Parentheses.Do(equation)
                    elif x == 7:
                        equation = Factorial.Do(equation)
                        equation = DigitSum.Do(equation)
                    elif x == 7:
                        equation = Negation.Do(equation)
                    elif x == 6:
                        equation = Average.Do(equation)
                        equation = Minimum.Do(equation)
                        equation = Maximum.Do(equation)
                    elif x == 5:
                        equation = Modulo.Do(equation)
                    elif x==4:
                        equation = Exponentiation.Do(equation)
                    elif x == 3:
                        equation = Unary.Do(equation)
                    elif x == 2:
                        equation = Division.Do(equation)
                        equation = Multiplication.Do(equation)
                    elif x== 1:
                        equation = Plus.Do(equation)
                        equation = Minus.Do(equation)

        return equation


