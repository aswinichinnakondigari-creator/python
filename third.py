from first import *# it will be copies entire first module
from second import * #it will be copies second module

import first as f
import second as s


f.f2()
s.f3()
s.f4()
f.f1()

"""
1.create a arithmetic.py module and define add,sub, mul,div, functions
which are tking 2 inputs  adn return respecctive output.

2.create a calc.py module and read 2 numbers from the user and call the add, mul, sub,div
 function from the arthemetic.py module by passing inputs.

"""