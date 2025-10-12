# The exercise template contains the file words.txt, which contains some English language words, one on each line.

# Please write a function named words(n: int, beginning: str), which returns a list containing n random words from the words.txt file. All words should begin with the string specified by the second argument.

# The same word should not appear twice in the list. If there are not enough words beginning with the specified string, the function should raise a ValueError exception.

# An example of the function in action:

# word_list = words(3, "ca")
# for word in word_list:
#     print(word)

# Sample output

# cat
# car
# carbon

# ========================

from random import randint, choice, shuffle


def get_words(file_name: str) -> list:
  words_list = []

  with open(file_name) as new_file:
    for line in new_file:
      word = line.strip()
      words_list.append(word)

  return words_list

# print(get_words("words.txt")) # testing


def words(n: int, beginning: str) -> list: 
  all_words = get_words("words.txt")
  filtered_words = []

  for word in all_words:
    if word.startswith(beginning) and word not in filtered_words:
      filtered_words.append(word)

  if len(filtered_words) >= n:
    shuffle(filtered_words)
    output_word_list = filtered_words[:n]
  else:
    raise ValueError(f"Insufficient matched words, only {len(filtered_words)} matches found.")
  
  return output_word_list


# Test Code:

# word_list = words(3, "ca")
# for word in word_list:
#     print(word)

# ========================
if __name__ == "__main__":
  pass
