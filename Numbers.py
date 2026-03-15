numbers = []

while True:
    user_input = input("Enter a number (or press Enter to quit): ")
    if user_input == "":
        break
    try:
        numbers.append(float(user_input))
    except ValueError:
        print("Please enter a valid number.")

# Sort descending and take the first five
numbers.sort(reverse=True)
print("\nThe five greatest numbers are:")
for num in numbers[:5]:
    print(num)