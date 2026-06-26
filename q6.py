def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    return


# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]

def find_first_negative(lst):
    count=0
    a=len(lst)
    while(count<a):
        if lst[count]<0:
         b=lst[count] #b contains the 1st negative number in the list
         count=a
         return b
         
        else:
             count=count+1
             
    return "No negatives"


ans=find_first_negative([3, 5, -1, 7, -2, 8])
print(ans)
#Expected ans is -1
ans=find_first_negative([2, 10, 7, 0])
print(ans)
#Expected ans is "No negatives"
