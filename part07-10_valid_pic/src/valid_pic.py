# In this exercise you will validate Finnish Personal Identity Codes (PIC).

# Please write a function named is_it_valid(pic: str), which returns True or False based on whether the PIC given as an argument is valid or not. Finnish PICs follow the format ddmmyyXyyyz, where ddmmyy contains the date of birth, X is the marker for century, yyy is the personal identifier and z is a control character.

# The program should check the validity by these three criteria:

#     The first half of the code is a valid, existing date in the format ddmmyy.
#     The century marker is either + (1800s), - (1900s) or A (2000s).
#     The control character is valid.

# The control character is calculated by taking the nine-digit number created by the date of birth and the personal identifier, dividing this by 31, and selecting the character at the index specified by the remainder from the string 0123456789ABCDEFHJKLMNPRSTUVWXY. For example, if the remainder was 12, the control character would be C.

# More examples and explanations of the uses of the PIC are available at the Digital and Population Data Services Agency.

# NB! Please make sure you do not share your own PIC, for example in the code you use for testing or through the course support channels.

# Here are some valid PICs you can use for testing:

#     230827-906F
#     120488+246L
#     310823A9877

# ========================

from datetime import datetime

def calculate_control(nine_digits: str) -> str:
  int_nine_digits = int(nine_digits)
  # print("int_nine_digits: ", int_nine_digits) # debugging
  remainder = int_nine_digits % 31
  reference_string = "0123456789ABCDEFHJKLMNPRSTUVWXY"

  control_char = reference_string[remainder]
  return control_char

def is_it_valid(pic: str) -> bool:
  day = int(pic[0:2])
  # print("day: ", day) # debugging
  month = int(pic[2:4])
  # print("month: ", month) # debugging
  year_yy = int(pic[4:6])
  # print("year: ", year) # debugging
  century = pic[6]
  # print("century: ", century) # debugging
  identifier = pic[7:10]
  # print("identifier: ", identifier) # debugging
  control = pic[-1]
  # print("control: ", control) # debugging
  nine_digits = pic[0:6] + identifier
  # print("nine_digits: ", nine_digits) # debugging
  validation_control = calculate_control(nine_digits)
  # print("validation_control: ", validation_control) # debugging

  # PIC length pre-check
  if len(pic) != 11:
    return False

  # Condition 1 - check century marker correct
  condition1 = True
  if century == "+":
    year = 1800 + year_yy
  elif century == "-":
    year = 1900 + year_yy
  elif century == "A":
    year = 2000 + year_yy
  else:
    condition1 = False
    return False

  # Condition 2 - check ddmmyy is valid using datetime
  try:
    datetime(year, month, day)
    condition2 = True
  except ValueError:
    condition2 = False
    return False

  # Condition 3 - check control char is correct based on calc
  condition3 = control == validation_control

  # A little verbose, but check all 3 conditions valid and return as such
  if condition1 and condition2 and condition3:
    valid_or_not = True
  else:
    valid_or_not = False

  return valid_or_not


# print(is_it_valid("230827-906F")) # testing
# print(is_it_valid("120488+246L")) # testing
# print(is_it_valid("310823A9877")) # testing


# ========================
if __name__ == "__main__":
  pass
