# In this exercise you will write an improved version of the Spell checker from the previous part.

# Just like in the previous version, the program should ask the user to type in a line of text. Your program should then perform a spell check, and print out feedback to the user, so that all misspelled words have stars around them. Additionally, the program should print out a list of suggestions for the misspelled words.

# Please have a look at the following two examples.
# Sample output

# write text: We use ptython to make a spell checker

# We use *ptython* to make a spell checker
# suggestions:
# ptython: python, pythons, typhon

# Sample output

# write text: this is acually a good and usefull program

# this is *acually* a good and *usefull* program
# suggestions:
# acually: actually, tactually, factually
# usefull: usefully, useful, museful

# The suggestions should be determined with the function get_close_matches from the Python standard library module difflib.

# ========================

# https://docs.python.org/3/library/difflib.html#difflib.get_close_matches

#  difflib.get_close_matches(word, possibilities, n=3, cutoff=0.6)

#     Return a list of the best “good enough” matches. word is a sequence for which close matches are desired (typically a string), and possibilities is a list of sequences against which to match word (typically a list of strings).

#     Optional argument n (default 3) is the maximum number of close matches to return; n must be greater than 0.

#     Optional argument cutoff (default 0.6) is a float in the range [0, 1]. Possibilities that don’t score at least that similar to word are ignored.

#     The best (no more than n) matches among the possibilities are returned in a list, sorted by similarity score, most similar first.

#       ```
#       >>> get_close_matches('appel', ['ape', 'apple', 'peach', 'puppy'])
#       ['apple', 'ape']
#       import keyword
#       >>> get_close_matches('wheel', keyword.kwlist)
#       ['while']
#       >>> get_close_matches('pineapple', keyword.kwlist)
#       []
#       >>> get_close_matches('accept', keyword.kwlist)
#       ['except']
#       ```

# ========================

import difflib


def get_wordlist(file_name: str) -> list:
  wordlist = []

  with open(file_name) as new_file:
    for line in new_file:
      wordlist.append(line.strip())

  return wordlist


# find and display mispelled words
def check_user_input(wordlist: list, user_input: str) -> list:
  user_input_list = user_input.split(" ")
  # print("user_input_list: ", user_input_list) # debug

  annotated_list = []
  mispelled_words = []

  for word in user_input_list:
    if word.lower() in wordlist:
      annotated_list.append(word)
    elif word.lower() not in wordlist:
      annotated_list.append(f"*{word}*")
      mispelled_words.append(word.lower())
  # print("annotated_list: ", annotated_list) # debug

  return annotated_list, mispelled_words


# use difflib.get_close_matches to get suggestions
def get_suggestions(wordlist: list, mispelled_words: list) -> dict:
  suggestions_dict = {}

  for word in mispelled_words:
    suggestions_list = difflib.get_close_matches(word, wordlist)
    # print("suggestions_list: ", suggestions_list) # debug
    suggestions_dict[word] = suggestions_list

  return suggestions_dict


# main function handles calling helpers and print statements
def main() -> None:
  wordlist = get_wordlist("wordlist.txt")
  # print("wordlist: ", wordlist) # debug

  # get user input string and check for mispelled words
  user_input = input("write text: ")
  annotated_list, mispelled_words = check_user_input(wordlist, user_input)

  # print feedback with highlighting for mispelled words
  annotated_string = " ".join(annotated_list)
  print(annotated_string)

  # get suggestions for mispelled words
  suggestions_dict = get_suggestions(wordlist, mispelled_words)

  # display suggestions to user
  print("suggestions: ")
  for key, values in suggestions_dict.items():
    print(f"{key}: {', '.join(values)}")


main() # test


# ========================
if __name__ == "__main__":
  pass
