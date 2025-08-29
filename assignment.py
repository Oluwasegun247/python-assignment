# ask user for input
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
#ask user for operation 
operation = input("Enter operation {+, -, *, /}: ")
#perform operation
if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation =="*":
    result = num1 * num2
elif operation == "/":
    result = num1/num2
else:
    result = "Error: Invalid operation"
#display user result
print (f"{num1} {operation} {num2} = {result}")


