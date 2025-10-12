# Please write a function named lottery_numbers(amount: int, lower: int, upper: int), which generates as many random numbers as specified by the first argument. All numbers should fall within the bounds lower to upper. The numbers should be stored in a list and returned. The numbers should be in ascending order in the returned list.

# As these are lottery numbers, no number should appear twice in the list.

# An example of how the function should work:

# for number in lottery_numbers(7, 1, 40):
#     print(number)

# Sample output

# 4
# 7
# 11
# 16
# 22
# 29
# 38

# ========================

# import random
# print(dir(random)) # testing
# help(random.Random) # testing
# help(random.randint) # testing
# help(random.choice) # testing
# help(random.shuffle) # testing
# help(random.sample) # testing

from random import randint, choice, shuffle, sample

def lottery_numbers(amount: int, lower: int, upper: int) -> list:
  ticket_to_freedom = []

  while len(ticket_to_freedom) < amount:
    drawn_number = randint(lower, upper)
    if drawn_number not in ticket_to_freedom:
      ticket_to_freedom.append(drawn_number)

  ticket_to_freedom.sort()
  return ticket_to_freedom

# print(lottery_numbers(7, 1, 40)) # testing


# ========================
if __name__ == "__main__":
  pass
