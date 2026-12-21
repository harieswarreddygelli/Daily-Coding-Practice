def safe_divide():
  # 'try' holds code that might fail at runtime
  try:
    num1_text = input("Enter the numerator (top number): ")
    num2_text = input("Enter the denominator (bottom number): ")

    # int() raises ValueError if the user types letters like "abc"
    numerator = int(num1_text)
    denominator = int(num2_text)

    # Dividing by 0 raises ZeroDivisionError
    result = numerator / denominator

  # Catch specific exceptions rather than a bare 'except:' so bugs stay visible
  except ValueError:
    print("Oops! Please enter whole numbers only (for example, 10 or 3).")

  except ZeroDivisionError:
    print("Oops! You cannot divide by zero. Try a non-zero bottom number.")

  # 'else' runs ONLY when no exception occurred inside 'try'
  else:
    print(f"Success! {numerator} divided by {denominator} is {result}.")

  # 'finally' ALWAYS runs—whether an error happened or everything succeeded
  finally:
    print("Calculation attempt finished.\n")

if '__name__'=='__main__':
    # Run the function
    safe_divide()