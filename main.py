# https://pynative.com/python-basic-exercise-for-beginners/
# Exercise 18: Check if a given year is a leap year
"""
A leap year is a year in the Gregorian calendar that contains an extra day, making it 366 days long instead of the usual 365. This extra day, February 29th, is added to keep the calendar synchronized with the Earth’s revolution around the Sun.
Rules for leap years: a year is a leap year if it’s divisible by 4, unless it’s also divisible by 100 but not by 400.
Write a code find if a given year is a leap year.

Given:

year1 = 2020 
# Output True

year2 = 2025
# Output False
"""

# Input for a year
YEAR = input("Enter a 4 digit year: ")

# Makes sure the input string can be an int
while YEAR.isdigit() is False:
    YEAR = input("You didnt enter a number, try again: ")

# Makes sure its 4 digits
while len(YEAR) != 4:
    YEAR = input("You didnt enter a 4 digit year, try again: ")

# Checks if YEAR is a leap yeay by checking if its divisible by 4 or if YEAR is divisible by 100 but not 400
# Then prints to console
YEAR = int(YEAR)
if YEAR % 4 == 0 or YEAR % 100 == 0 and YEAR % 400 == 1:
    print(f"{YEAR} is a leap year")
else:
    print(f"{YEAR} is NOT a leap year")
