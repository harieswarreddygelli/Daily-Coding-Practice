# The try block lets you test a block of code for errors.
try:
  # Convert user text into an integer (fails if text is not a valid whole number)
  number = int(input("Enter a number: "))

  # Divide 100 by the number (fails if number is 0)
  answer = 100 / number
  
