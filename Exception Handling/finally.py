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
  
else:
  print("Nothing went wrong")

# The finally block lets you execute code, regardless of the result of the try- and except blocks.
# Runs in every case: success, ValueError, or ZeroDivisionError
finally: 
  print("Done checking your input.")