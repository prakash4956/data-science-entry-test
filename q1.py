def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    return


# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

def swap(x,y):
 if type(x) is int and type(y) is int:
   z=x
   x=y
   y=z
   print(f"Swapped value of x is {x} and y is {y}")
   return 0
   
 else:
  return -1

check=swap(10,8)
if check==-1:
    print("Variables are not swapped")
check=swap("Apple",10)
if check==-1:
    print("Variables are not swapped")
check=swap(9,17)
if check==-1:
    print("Variables are not swapped")
