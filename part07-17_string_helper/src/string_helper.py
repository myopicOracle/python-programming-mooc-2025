# https://programming-25.mooc.fi/part-7/5-creating-modules

# Please write a module named string_helper, which contains the following functions:

# The function change_case(orig_string: str) creates and returns a new version of the parameter string. The lowercase letters in the original should be uppercase, and uppercase letters should be lowercase.

# The function split_in_half(orig_string: str) splits the parameter string in half, and returns the results in a tuple. If the original has an odd number of characters, the first half should be shorter.

# The function remove_special_characters(orig_string: str) returns a new version of the parameter string, with all special characters removed. Only lowercase and uppercase letters, numbers and spaces are allowed in the returned string.

# ========================

from string import ascii_lowercase, ascii_uppercase, digits


def get_ascii() -> tuple:

  uppercase_list = list(ascii_uppercase)
  # print("uppercase_list: ", uppercase_list) # debug
  lowercase_list = list(ascii_lowercase)
  # print("lowercase_list: ", lowercase_list) # debug
  digits_list = list(digits)
  # print("digits_list: ", digits_list) # debug

  return uppercase_list,  lowercase_list,  digits_list


def change_case(orig_string: str) -> str:
  uppercase = get_ascii()[0]
  # print("uppercase: ", uppercase) # debug 
  lowercase = get_ascii()[1]
  # print("lowercase: ", lowercase) # debug 

  string_to_list = list(orig_string)
  # print("string_to_list: ", string_to_list) # debug 

  mutated_list = []
  for char in string_to_list:
    # print("char: ", char) # debug 
    if char in uppercase:
      new_char = char.lower()
      # print("new_char: ", new_char) # debug 
      mutated_list.append(new_char)
      # print("mutated_list: ", mutated_list) # debug 
    elif char in lowercase:
      new_char = char.upper()
      # print("new_char: ", new_char) # debug 
      mutated_list.append(new_char)
      # print("mutated_list: ", mutated_list) # debug 
    else:
      mutated_list.append(char)
      # print("mutated_list: ", mutated_list) # debug 
  
  mutated_string = "".join(mutated_list)
  return mutated_string


def split_in_half(orig_string: str) -> tuple: 
  # for a string like "four", where length is 4, midpoints are index 1 and 2 -> midpoint-left = len/2 -1. and midpoint-right = len/2
  # for string like "bee", where length is 3, midpoint is index 1 -> midpoint = len/2
  midpoint = len(orig_string) // 2

  left_half = orig_string[ : midpoint]
  right_half = orig_string[midpoint : ]

  return left_half, right_half


def remove_special_characters(orig_string: str) -> str:
  lower, upper, digits = get_ascii()
  the_usual_suspects = [" "] + lower + upper + digits
  # print("non-special chars: ", the_usual_suspects) # debug

  string_to_list = list(orig_string)

  new_list = []
  for char in string_to_list:
    if char in the_usual_suspects:
      new_list.append(char)
  
  cleaned_string = "".join(new_list)
  return cleaned_string


# ========================
if __name__ == "__main__":

  my_string = "Well hello there!"

  print(change_case(my_string))

  p1, p2 = split_in_half(my_string)

  print(p1)
  print(p2)

  m2 = remove_special_characters("This is a test, lets see how it goes!!!11!")
  print(m2)
