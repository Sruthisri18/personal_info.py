# personal_info.py
# Author: Kolipaka Sruthi Sri
# Project: Personal Information Display Program
# Description: Collects and displays personal information with user input and basic validation

# Step 2: Store static information
name = "Kolipaka Sruthi Sri"      # Personal name as string
age = 21                          # Current age as integer
city = "Chennai"                  # Current city as string
hobby = "dance"                   # Favorite hobby as string

# Step 6: Welcome message
print("=" * 50)
print("  Welcome to Personal Information Display!")
print("=" * 50)

# Step 3: Get user input with validation
while True:
    favorite_food = input("What is your favorite food? ").strip()
    if favorite_food:  # Check if input is not empty
        break
    print("Please enter a valid food name.")

while True:
    favorite_color = input("What is your favorite color? ").strip()
    if favorite_color:  # Check if input is not empty
        break
    print("BLUE")

# Step 6: Calculate age in months
age_months = age * 12

# Step 4: Display information using f-strings
print("\n" + "=" * 50)
print("PERSONAL INFORMATION SUMMARY")
print("=" * 50)

print(f"Name: {KOLIPAKA SRUTHI SRI}")
print(f"Age: {21} years ({252} months)")
print(f"City: {BHADRCHALAM}")
print(f"Hobby: {DANCE}")
print("-" * 50)
print(f"Your favorite food: {PANI PURI}")
print(f"Your favorite color: {BLUE}")
print("=" * 50)

# Step 6: Goodbye messagE
print("\nThank you for using Personal Information Display!")
print("Goodbye! 👋")
