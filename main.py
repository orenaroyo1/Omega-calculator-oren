#hello here will be the code
from Calculator import Calculator
import sys
print(sys.version)
my_calc = Calculator()
while True:
    get = input("Enter equation: ").strip()
    result = my_calc.solve(get)
    print(result)
