seasons = ("Winter", "Spring", "Summer", "Autumn")

month = int(input("Enter the number of the month (1-12): "))

# December (12), January (1), and February (2) are Winter.
# Dividing by 3 and handling the December wrap-around:
if month in [12, 1, 2]:
    index = 0
elif month in [3, 4, 5]:
    index = 1
elif month in [6, 7, 8]:
    index = 2
else:
    index = 3

print(f"The season is {seasons[index]}.")
