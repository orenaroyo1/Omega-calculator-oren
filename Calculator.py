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

    def __init__(self):
        self.Average = Average()
        self.Division = Division()
        self.Exponentiation = Exponentiation()
        self.Factorial = Factorial()
        self.Maximum = Maximum()
        self.Minimum = Minimum()
        self.Minus = Minus()
        self.Modulo = Modulo()
        self.Multiplication = Multiplication()
        self.Negation = Negation()
        self.Parentheses = Parentheses()
        self.Plus = Plus()
        self.Unary = Unary()
        self.DigitSum = DigitSum()
        self.ListOperators = Operators.get_ListOperators()
        self.intensity = Operators.get_Precedence_intensity()

    def solve(self,equation):

        for i in range(len(equation)):
            char = equation[i]
            if not ((char in self.ListOperators) or (char == '.') or (char.isdigit())):
                return "There are invalid characters!  - " + equation

        if equation.find("..") != -1:
            return "There are invalid characters!"

        equation = equation.replace(" ", "")
        for key in sorted(self.intensity.keys(), reverse=True):
            while (any(char in equation for char in self.intensity[key]) and self.intensity[key] != ''):
                if (equation.find("--") == -1) and "--" in self.intensity[key]:
                    break
                for i in range(len(equation)):
                    char = equation[i]
                    if not ((char in self.ListOperators) or (char == '.') or (char.isdigit())):
                        return equation
                if key == 8:
                        equation = self.Unary.Do(equation)
                        equation = self.Parentheses.Do(equation, self) 
                elif key == 7:
                        equation = self.Factorial.Do(equation)
                        equation = self.DigitSum.Do(equation)
                        equation = self.Negation.Do(equation)
                elif key == 6:
                        equation = self.Average.Do(equation)
                        equation = self.Minimum.Do(equation)
                        equation = self.Maximum.Do(equation)
                elif key == 5:
                        equation = self.Modulo.Do(equation)
                elif key ==4:
                        equation = self.Exponentiation.Do(equation)
                elif key == 3:
                        equation = self.Unary.Do(equation)
                elif key == 2:
                        equation = self.Division.Do(equation)
                        equation = self.Multiplication.Do(equation)
                elif key == 1:
                        equation = self.Plus.Do(equation)
                        equation = self.Minus.Do(equation)

        return equation


