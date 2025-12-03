'''
Write a short program that, when given a date, calculates the age
between the current date and the given date.

An example input and output might look like:
a. 01-01-1990 should return 35
b. 04-12-1972 should return 53
'''

from datetime import datetime, date


def age(dob_str):
    today = date.today()
    # Converting string date of birth to date object for calculations
    dob = datetime.strptime(dob_str, "%d-%m-%Y").date()
    age = today.year - dob.year

    # If their birthday has not happened yet this year, deduct 1
    if (today.month, today.day) < (dob.month, dob.day):
        age -= 1

    print(age)  # For our test cases
    return age


# Test cases
age("01-01-1990")
age("04-12-1972")
