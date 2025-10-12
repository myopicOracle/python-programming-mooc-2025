# Please familiarize yourself with the Python module fractions. Use it to write a function named fractionate(amount: int), which takes the number of parts as its argument. The function should divide the number 1 into as many equal sized fractions as is specified by the argument, and return these in a list.

# An example of the function in action:

# for p in fractionate(3):
#     print(p)

# print()

# print(fractionate(5))

# Sample output

# 1/3
# 1/3
# 1/3

# [Fraction(1, 5), Fraction(1, 5), Fraction(1, 5), Fraction(1, 5), Fraction(1, 5)]

# ========================

import fractions  

# print(dir(fractions))
# help(fractions.Fraction)
# help(fractions.Fraction.numerator)
# help(fractions.Fraction.denominator)

def fractionate(amount: int) -> list:
  fractionalized_reciprocal = fractions.Fraction(1, amount)
  # print(fractionalized_reciprocal) # debugger

  output = []

  for i in range(amount):
    output.append(fractionalized_reciprocal)

  # print(output) # debugger

  return output


# for p in fractionate(3): # testing
    # print(p) # testing

# print() # testing

# print(fractionate(5)) # testing


# ========================
if __name__ == "__main__":
  pass
