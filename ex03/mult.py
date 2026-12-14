num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = num1 * num2

if result > 0:
    print("The result is positive")
elif result < 0:
    print("The result is negative")
else:
    print("The result is zero")

print(result)
