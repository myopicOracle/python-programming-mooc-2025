# The Python module string contains some string constants, which define certain groups of characters. These include for example lowercase letters and punctuation characters. Please familiarize yourself with these constants, and then write a function named separate_characters(my_string: str). The function takes a string as its argument, and it should separate the characters in the string into three other strings, and return these in a tuple:

#     The first string should contain the lowercase and uppercase ASCII letters (string constant ascii_letters)
#     The second string should contain all punctuation characters defined by the string constant punctuation
#     The third string should contain all the other characters (including whitespace)

# The characters should appear in the three strings in the same order as they appeared in the original string.

# An example of the function in action:

# parts = separate_characters("Olé!!! Hey, are ümläüts wörking?")
# print(parts[0])
# print(parts[1])
# print(parts[2])

# Sample output

# OlHeyaremltswrking
# !!!,?
# é  üäü ö

# ========================

import string

# print(dir(string))
# print("letters contains: ", string.ascii_letters, " | Type: ", type(string.ascii_letters))
# print("punctuation contains: ", string.punctuation, " | Type: ", type(string.punctuation))


def separate_characters(my_string: str) -> tuple:
  all_chars = list(my_string)
  letters_list = []
  punctuation_list = []
  other_list = []

  letters = list(string.ascii_letters)
  # print(letters) # debugging
  punctuation = list(string.punctuation)
  # print(punctuation) # debugging

  for char in all_chars:
    if char in letters:
      letters_list.append(char)
      # print(letters_list) # debugging
    elif char in punctuation: 
      punctuation_list.append(char)
      # print(punctuation_list) # debugging
    else:
      other_list.append(char)
      # print(other_list) # debugging

  output_letters = "".join(letters_list)
  output_punctuation = "".join(punctuation_list)
  output_other = "".join(other_list)

  return output_letters, output_punctuation, output_other

# parts = separate_characters("Olé!!! Hey, are ümläüts wörking?") # testing
# print(parts[0]) # testing
# print(parts[1]) # testing
# print(parts[2]) # testing

# ========================
if __name__ == "__main__":
  pass
