def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    return


# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"


def string_reverse(s):
 if type(s) is str:
  reverse_string=s[::-1]
  #reverse the string if type is string
 
 else:
  reverse_string=-1
  #Error Code=-1 if s is not a string
 return reverse_string

var=string_reverse("Hello World")
print(var)
var=string_reverse("Python")
print(var)
