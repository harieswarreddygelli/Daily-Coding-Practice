try:
  # Convert user text into an integer (fails if text is not a valid whole number)
  number = int(input("Enter a number: "))

  # Divide 100 by the number (fails if number is 0)
  answer = 100 / number
# Runs only when int() fails because of invalid text like "hello"
except ValueError:
  print("Error: Please type a valid whole number, such as 5.")

  # Runs only when dividing by 0
except ZeroDivisionError:
  print("Error: Dividing by zero is not allowed.")
  
#   The else block lets you execute code when there is no error.
else:
  print("Nothing went wrong")