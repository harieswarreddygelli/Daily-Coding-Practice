try:
  # Convert user text into an integer (fails if text is not a valid whole number)
  number = int(input("Enter a number: "))

  # Divide 100 by the number (fails if number is 0)
  answer = 100 / number
# The except block lets you handle the error.

# Runs only when int() fails because of invalid text like "hello"
except ValueError:
  print("Error: Please type a valid whole number, such as 5.")

  # Runs only when dividing by 0
except ZeroDivisionError:
  print("Error: Dividing by zero is not allowed.")
  
# Note: When no except is used it shows an error ; A try must atleast have one except and can have many 