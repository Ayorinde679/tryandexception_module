def addnumbers(num1, num2):
    try:
        return num1 + num2
    except TypeError :
        return "Error: Both inputs must be numbers."


print(addnumbers(5, 10))
print(addnumbers(-3, 7))
print(addnumbers(7 , "a")) #this will raise a TypeError
print("Execution Complete ")
