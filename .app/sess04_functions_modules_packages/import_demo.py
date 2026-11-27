# Python script demonstrating how to import a module and use its code in
# the current script

# Import (bring in) the code from the greetings module
from sess04_functions_modules_packages.greetings import greet

# Prompt the user for their name
username = input("Please enter your name:\n")

# Use the'greet' function from the 'greetings' module to greet the user
print(greet(username))