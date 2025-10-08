# Please write an improved version of your password generator. The function now takes three arguments:

#     If the second argument is True, the generated password should also contain one or more numbers.
#     If the third argument is True, the generated password should also contain one or more of these special characters: !?=+-()#.

# Despite these two additional arguments, the password should always contain at least one lowercase alphabet. You may assume the function will only be called with combinations of arguments that are possible to formulate into passwords following these rules. That is, the arguments will not specify e.g. a password of length 2 which contains both a number and a special characters, for then there would not be space for the mandatory lowercase letter.

# An example of how the function should work:

# for i in range(10):
#     print(generate_strong_password(8, True, True))

# Sample output

# 2?0n+u31
# u=m4nl94
# n#=i6r#(
# da9?zvm?
# 7h)!)g?!
# a=59x2n5
# (jr6n3b5
# 9n(4i+2!
# 32+qba#=
# n?b0a7ey

# ========================

from string import ascii_lowercase, digits
from random import randint, choice, shuffle

def generate_strong_password(num: int, condition_1: bool, condition_2: bool) -> str:
  password_list = []

  alphabet = list(ascii_lowercase)
  # print(alphabet) # testing
  numbers = list(digits)
  # print(numbers) # testing
  special_chars = list("!?=+-()#")
  # print(special_chars) # testing

  if condition_1 and condition_2:
    possible_chars = alphabet + numbers + special_chars
    password_list.append(choice(alphabet))
    password_list.append(choice(numbers))
    password_list.append(choice(special_chars))

    while len(password_list) < num:
      char = choice(possible_chars)
      password_list.append(char)

    shuffle(password_list)

  elif condition_1 and not condition_2:
    possible_chars = alphabet + numbers
    password_list.append(choice(alphabet))
    password_list.append(choice(numbers))

    while len(password_list) < num:
      char = choice(possible_chars)
      password_list.append(char)

    shuffle(password_list)

  elif not condition_1 and condition_2:
    possible_chars = alphabet + special_chars
    password_list.append(choice(alphabet))
    password_list.append(choice(special_chars))

    while len(password_list) < num:
      char = choice(possible_chars)
      password_list.append(char)

    shuffle(password_list)

  else:
    possible_chars = alphabet
    password_list.append(choice(alphabet))

    while len(password_list) < num:
      char = choice(possible_chars)
      password_list.append(char)

    shuffle(password_list)

  password = "".join(password_list)
  return password


# print(generate_strong_password(8, True, True)) # testing


# ========================
if __name__ == "__main__":
  pass
