num1 = float(input("Enter the First num :"))
num2 = float(input("Enter the second num :"))

print ("Chose an operation:")
print("1 -Addition")
print("2 - Subtraction")
print("3 - Multiplication")
print("4 - Division")

choise=input("Enter your choise:")

if choise =="1":
    print ("Result =",num1+num2)
elif choise =="2":
    print ("Result =",num1 -num2)
elif choise =="3":
    print("Result =",num1*num2)
elif choise =="4":
        if num2 !=0:
            print("Result =",num1/num2)
        else:
            print("Error:cannot divide by zero")
else:
    print("invalid choise!")
