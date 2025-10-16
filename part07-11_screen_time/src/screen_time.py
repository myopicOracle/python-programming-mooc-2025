# Please write a program for recording the amount of time the user has spent in front of a television, computer or mobile device screen over a specific period of time.

# The program should work as follows:
# Sample output

# Filename: late_june.txt
# Starting date: 24.6.2020
# How many days: 5
# Please type in screen time in minutes on each day (TV computer mobile):
# Screen time 24.06.2020: 60 120 0
# Screen time 25.06.2020: 0 0 0
# Screen time 26.06.2020: 180 0 0
# Screen time 27.06.2020: 25 240 15
# Screen time 28.06.2020: 45 90 5
# Data stored in file late_june.txt

# The user will input each day on a separate line, and the entries will contain three numbers separated by spaces, representing minutes.

# With the above input, the program should store the data in a file named late_june.txt. The contents should look like this:
# Sample data

# Time period: 24.06.2020-28.06.2020
# Total minutes: 780
# Average minutes: 156.0
# 24.06.2020: 60/120/0
# 25.06.2020: 0/0/0
# 26.06.2020: 180/0/0
# 27.06.2020: 25/240/15
# 28.06.2020: 45/90/5

# ========================

from datetime import datetime, timedelta
# print(dir(timedelta))


def get_user_input() -> dict:
  user_inputs = {}
  daily_screentime = {}

  file_name = input("Filename: ")
  user_inputs["file_name"] = file_name

  starting_date = datetime.strptime(input("Starting date: "), "%d.%m.%Y")
  user_inputs["start"] = starting_date.strftime("%d.%m.%Y")

  num_days = int(input("How many days: "))
  user_inputs["days"] = num_days

  ending_date = starting_date + timedelta(days=(num_days-1))
  user_inputs["end"] = ending_date.strftime("%d.%m.%Y")

  print("Please type in screen time in minutes on each day (TV computer mobile):")
  increment_delta = timedelta(days=1)
  current_day = starting_date

  for i in range(num_days):
    screentime = input(f"Screen time {current_day.strftime("%d.%m.%Y")}: ")
    parts = screentime.split(" ")
    daily_screentime[current_day.strftime("%d.%m.%Y")] = parts
    current_day += increment_delta

  user_inputs["daily_screentime"] = daily_screentime

  total_screentime = 0
  for day in user_inputs["daily_screentime"].values():
    for time in day:
      total_screentime += int(time)
  
  user_inputs["total_screentime"] = total_screentime

  # print("user_inputs: ", user_inputs) # debugging
  # print("daily_screentime: ", daily_screentime) # debugging
  # print("starting_date: ", starting_date) # debugging
  # print("num_days: ", num_days) # debugging

  return user_inputs


def save_file() -> None:
  user_inputs = get_user_input()

  with open(user_inputs["file_name"], "w") as new_file:
    new_file.write(f"Time period: {user_inputs["start"]}-{user_inputs["end"]}\n")
    new_file.write(f"Total minutes: {user_inputs["total_screentime"]}\n")
    new_file.write(f"Average minutes: { user_inputs["total_screentime"] / user_inputs["days"] }\n")
    for day, times in user_inputs["daily_screentime"].items():
      new_file.write(f"{day}: {times[0]}/{times[1]}/{times[2]}\n")
  
  print(f"Data stored in file {user_inputs["file_name"]}")


save_file()


# ========================
if __name__ == "__main__":
  pass
