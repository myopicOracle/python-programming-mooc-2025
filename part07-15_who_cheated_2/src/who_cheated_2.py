# You have the CSV files from the previous exercise at your disposal again. Please write a function named final_points(), which returns the final exam points received by the students, in a dictionary format, following these criteria:

#     If there are multiple submissions for the same task, the submission with the highest number of points is taken into account.
#     If the submission was made over 3 hours after the start time, the submission is ignored.

# The tasks are numbered 1 to 8, and each submission is graded with 0 to 6 points.

# In the dictionary returned the key should be the name of the student, and the value the total points received by the student.

# Hint: nested dictionaries might be a good approach when processing the tasks and submission times of each student.

# ========================

import csv
from datetime import datetime, timedelta


def read_file(file_name: str) -> list:
  output_matrix = []

  with open(file_name) as new_file:
    for line in csv.reader(new_file, delimiter=";"):
      output_matrix.append(line)
  
  return output_matrix


def final_points() -> dict:
  students_dict = {}
  times_matrix = read_file("start_times.csv")
  # print("times_matrix: ", times_matrix) # debug
  submissions_matrix = read_file("submissions.csv")
  # print("submissions_matrix: ", submissions_matrix) # debug
  TIME_LIMIT = 3 * 60 * 60

  for person in times_matrix:
    points_dict = {}
    name = person[0]
    start_time = datetime.strptime(person[1], "%H:%M")

    for submission in submissions_matrix:

      if submission[0] == name:
        end_time = datetime.strptime(submission[-1], "%H:%M")
        task = submission[1]
        points = int((submission[2]))

        duration = end_time - start_time
        duration_seconds = duration.seconds

        if duration_seconds < TIME_LIMIT:
          if task not in points_dict:
            points_dict[task] = points
          elif task in points_dict:
            current_highest = points_dict[task]
            points_dict[task] = max(current_highest, points)

      # print("points_dict: ", points_dict) # debug

      total_points = 0
      for points in points_dict.values():
        total_points += points

      students_dict[name] = total_points

  return students_dict


# print(final_points()) # test


# ========================
if __name__ == "__main__":
  pass
