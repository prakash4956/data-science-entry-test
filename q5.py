def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    return


# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3

def check_divisibility(num, divisor):
 if type(num) is int and type(divisor) is int:
  z=num/divisor
  Value=(z.is_integer())
  
 else:
  Value=False
 return Value


v=check_divisibility(10,2)
print(v)
v=check_divisibility(7,3)
print(v)
