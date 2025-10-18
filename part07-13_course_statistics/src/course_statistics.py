# Part 1: Retrieving the list of active courses

# At the address https://studies.cs.helsinki.fi/stats-mock/api/courses you will find basic information about some of the courses offered by the University of Helsinki Department of Computer Science, in JSON format.

# Please write a function named retrieve_all(), which retrieves the data of all the courses which are currently active (the field enabled has the value true). These should be returned as a list of tuples, in the following format:
# Sample output

# [
#     ('Full Stack Open 2020', 'ofs2019', 2020, 201),
#     ('DevOps with Docker 2019', 'docker2019', 2019, 36),
#     ('DevOps with Docker 2020', 'docker2020', 2020, 36),
#     ('Beta DevOps with Kubernetes', 'beta-dwk-20', 2020, 28)
# ]

# Each tuple contains the following fields from the original data:

#     the name of the course: fullName
#     name
#     year
#     the sum of the values listed in exercises

# NB: It is essential that you retrieve the data with the function urllib.request.urlopen, or the automated tests may not work correctly.

# NB2: The tests are designed so that they slightly modify the data retrieved from the internet, to make sure you do not hard-code your return values.

# ========================

import urllib.request, json

def retrieve_all() -> list:
  list_of_tuples = []
  
  my_request = urllib.request.urlopen("https://studies.cs.helsinki.fi/stats-mock/api/courses")
  # print(my_request) # debug

  courses = json.load(my_request)
  # print(courses) # debug

  for course in courses:

    if course['enabled']:
      full_name = course['fullName']
      short_name = course['name']
      year = course['year']
      exercises_list = course['exercises']
      num_exercises = sum(exercises_list)

      list_of_tuples.append((full_name, short_name, year, num_exercises))

  return list_of_tuples


# print(retrieve_all()) # test


# ========================

# Part 2: Retrieving the data for a single course

# Each course also has its own URL, where more specific weekly data about the course is available. The URLs follow the format https://studies.cs.helsinki.fi/stats-mock/api/courses/****/stats, where you would replace the stars with the contents of the field name for the course you want to access.

# For example, the data for the course docker2019 is at the address https://studies.cs.helsinki.fi/stats-mock/api/courses/docker2019/stats.

# Please write a function named retrieve_course(course_name: str), which returns statistics for the specified course, in dictionary format.

# For example, the function call retrieve_course("docker2019") would return a dictionary with the following contents:
# Sample output

# {
#     'weeks': 4,
#     'students': 220,
#     'hours': 5966,
#     'hours_average': 27,
#     'exercises': 4988,
#     'exercises_average': 22
# }

# The values in the dictionary are determined as follows:

#     weeks: the number of JSON object literals retrieved
#     students: the maximum number of students in all the weeks
#     hours: the sum of all hour_total values in the different weeks
#     hours_average: the hours value divided by the students value (rounded down to the closest integer value)
#     exercises: the sum of all exercise_total values in the different weeks
#     exercises_average: the exercises value divided by the students value (rounded down to the closest integer value)


# ========================

# URL Format: https://studies.cs.helsinki.fi/stats-mock/api/courses/****/stats

def retrieve_course(course_name: str) -> dict:
  course_filtered = {}

  url = f"https://studies.cs.helsinki.fi/stats-mock/api/courses/{course_name}/stats"
  # print(url) # debug

  # make api request
  request = urllib.request.urlopen(url)
  course_raw = json.load(request)
  # print("type: ", type(course_raw), " | course_raw: ", course_raw) # debug

  # helper variables
  students_list = []
  hours_list = []
  exercises_list = []

  for stats in course_raw.values():
    students_list.append(stats['students'])
    hours_list.append(stats['hour_total'])
    exercises_list.append(stats['exercise_total'])

  # main variables to return
  weeks = len(course_raw)
  # print("weeks: ", weeks) # debug
  students = max(students_list)
  # print("students: ", students) # debug
  hours = sum(hours_list)
  # print("hours: ", hours) # debug
  hours_average = hours // students
  # print("hours_average: ", hours_average) # debug
  exercises = sum(exercises_list)
  # print("exercises: ", exercises) # debug
  exercises_average = exercises // students
  # print("exercises_average: ", exercises_average) # debug

  # create the dict
  course_filtered['weeks'] = weeks
  course_filtered['students'] = students
  course_filtered['hours'] = hours
  course_filtered['hours_average'] = hours_average
  course_filtered['exercises'] = exercises
  course_filtered['exercises_average'] = exercises_average

  return course_filtered


# print(retrieve_course("docker2019")) # test


# ========================
if __name__ == "__main__":
  pass
