# The file start_times.csv contains individual start times for a programming exam, in the format name;hh:mm. An example:

# jarmo;09:00
# timo;18:42
# kalle;13:23

# Additionally, the file submissions.csv contains points and handin times for individual exercises. The format here is name;task;points;hh:mm. An example:

# jarmo;1;8;16:05
# timo;2;10;21:22
# jarmo;2;10;19:15
# jne...

# Your task is to find the students who spent over 3 hours on the exam tasks. That is, any student whose any task was handed in over 3 hours later than their exam start time is labelled a cheater. There may be more than one submission for the same task for each student. You may assume all times are within the same day.

# Please write a function named cheaters(), which returns a list containing the names of the students who cheated

# ========================

# Relevant concepts: datetime.datetime(), dattime.timedelta(), csv.reader(), datetime.datetime.strptime(), datetime.datetime.strftime()

import csv
from datetime import datetime, timedelta
# NB: remember that strptime, strftime are methods of datetime.datetime, cannot be imported


def read_file(file_name: str) -> list:
  data_matrix = []

  with open(file_name) as new_file:
    for line in csv.reader(new_file, delimiter=";"):
      data_matrix.append(line)

  return data_matrix


# def cheaters(file_times: str, file_submissions: str) -> list:
def cheaters() -> list:
  list_of_cheaters = []
  TIME_LIMIT = ( 3 * 60 * 60 ) # 3 hours expressed in seconds
  file_times = "start_times.csv"
  file_submissions = "submissions.csv"

  times_data = read_file(file_times)
  # print("times_data: ", times_data) # debug
  submissions_data = read_file(file_submissions)
  # print("submissions_data: ", submissions_data) # debug

  # find highest time delta for each test-taker
  for person in times_data:
    current_highest_in_seconds = 0
    start_time = datetime.strptime(person[1], "%H:%M")
    # print("start_time obj: ", start_time) # debug

    for submission in submissions_data:

      if submission[0] == person[0]:
        end_time = datetime.strptime(submission[-1], "%H:%M")
        # print("end_time obj: ", end_time) # debug

        duration = end_time - start_time
        # print("duration timedelta obj: ", duration) # debug

        # print("duration.seconds: ", duration.seconds) # debug
        # print("current_highest_in_seconds: ", current_highest_in_seconds) # debug

        if duration.seconds > current_highest_in_seconds:
          current_highest_in_seconds = duration.seconds

    # print("TIME_LIMIT: ", TIME_LIMIT) # debug
    # print("current_highest_in_seconds: ", current_highest_in_seconds) # debug

    if current_highest_in_seconds > TIME_LIMIT:
      this_person_is_a_cheater = person[0]
      list_of_cheaters.append(this_person_is_a_cheater)

  return list_of_cheaters


# print(cheaters("start_times.csv", "submissions.csv")) # test


# ========================
if __name__ == "__main__":
  pass
