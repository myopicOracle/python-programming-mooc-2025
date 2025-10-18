# Let's have a look at a JSON file, which contains some information about students in the following format:

# [
#     {
#         "name": "Peter Pythons",
#         "age": 27,
#         "hobbies": [
#             "coding",
#             "knitting"
#         ]
#     },
#     {
#         "name": "Jean Javanese",
#         "age": 24,
#         "hobbies": [
#             "coding",
#             "rock climbing",
#             "reading"
#         ]
#     }
# ]

# Please write a function named print_persons(filename: str), which reads a JSON file in the above format, and prints the contents as shown below. The file may contain any number of entries.
# Sample output

# Peter Pythons 27 years (coding, knitting)
# Jean Javanese 24 years (coding, rock climbing, reading)

# The hobbies should be listed in the same order as they appear in the JSON file.

# ========================

import json 

def print_persons(filename: str) -> None:

  with open(filename) as new_file:
    data = new_file.read()
    # print(data) # debug

  persons = json.loads(data)
  # print(persons) # debug

  for person in persons:
    name = person['name']
    age = person['age']
    hobbies_list = person['hobbies']
    hobbies_str = ", ".join(hobbies_list)
    print(f"{name} {age} years ({hobbies_str})")


# print_persons("file1.json") # test
# print_persons("file2.json") # test
# print_persons("file3.json") # test


# ========================
if __name__ == "__main__":
  pass
