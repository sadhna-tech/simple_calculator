# Simple Calculator Project
# Beginner Friendly Python Program

print("🧮 SIMPLE CALCULATOR")
print("-" * 25)

print("Choose operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("\nEnter choice (1/2/3/4): ")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if choice == "1":
    result = num1 + num2
    print("\nResult:", result)

elif choice == "2":
    result = num1 - num2
    print("\nResult:", result)

elif choice == "3":
    result = num1 * num2
    print("\nResult:", result)

elif choice == "4":
    if num2 != 0:
        result = num1 / num2
        print("\nResult:", result)
    else:
        print("\n❌ Error: Cannot divide by zero")

else:
    print("\n❌ Invalid choice")