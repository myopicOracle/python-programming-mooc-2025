# Please write a function which creates passwords of a desired length, consisting of lowercase characters a to z.

# An example of how the function should work:

# for i in range(10):
#     print(generate_password(8))

# Sample output

# lttehepy
# olsxttjl
# cbjncrzo
# dwxqjdgu
# gpfdcecs
# jabyvgar
# xnbbonbl
# ktmsjyww
# ejhprmel
# rjkoacib

# ========================

from string import ascii_lowercase
# print(ascii_lowercase)

from random import randint, seed
# help(randint)
# help(seed)

def generate_password(num: int) -> str:
  lowercase_chars = list(ascii_lowercase)
  password_list = []

  # seed(101) # testing

  for i in range(num):
    seed(randint(1, 1000))
    index = randint(0, len(lowercase_chars) - 1)
    char = lowercase_chars[index]
    password_list.append(char)

  password = "".join(password_list)
  return password

# print(generate_password(8)) # testing


# ========================
if __name__ == "__main__":
  pass
