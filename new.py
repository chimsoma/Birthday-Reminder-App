"""

# An introductory program
# This is a simple program that introduces myself

print("My name is Hope")
print("I am 20 years old")
print("My favorite food is spaghetti")
print("My favorite hobby is playing basketball")
"""
"""
# This program is about my big day
print("Today is the big day! I am going to my first interview")
print("I am very nervous but I am also excited!")

# Getting ready
print("I woke up late and had to rush to get ready")
print("I put on my best outfit because I want to make a good impression")
print("I arrived at the interview location, waited for my turn, and gave the best performance I could")
"""
"""
# A simple conversation program between two people
# Person A
print("Hi, my name is Josh. I am an AI engineer.")
print("What is your name?")
# Person B
print("Hi Josh, my name is Jane. I am a frontend developer.")
print("How long have you been working as an AI engineer?")
# Person A
print("It's nice to meet you Jane! I have been working as an AI engineer for 5 years now.")
# Person B
print("That's impressive! I have been working as a frontend developer for 5 years")
print("Let's work together on a project sometime!")
# Person A
print("I would love that too!")
"""
"""
# A simple program that stores personal information about a person
name = "Frank Underwood"
age = 53
height = 6.0
is_student = False # This variable indicates whether the person is a student or not

print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is Student:", is_student)
"""
"""
# A simple program that stores a customer's order
customer_name = "Frank"
food = "Pizza"
quantity = 5 
price = 15.99
is_paid = True

# This is a summary of the customer's order
print("Customer Name:", customer_name)
print("Food Ordered:", food)
print("Quantity:", quantity)
print("Price per Item:", price)
print("Payment Status:", is_paid)
"""
"""
# A simple program that stores an employee's information

employee_name = "Frank Underwood"
job_title = "Chairman"
duration_of_employment = 10
monthly_salary = 10000.00
is_employed = True
annual_salary = monthly_salary * 12 

print("Employee Name:", employee_name)
print("Job Title:", job_title)
print("Duration of Employment:", duration_of_employment, "years")
print("Employment Status:", is_employed)
print("Monthly Salary:", monthly_salary)
print("Annual Salary:", annual_salary)
"""
"""
# A simple recipt program for a small shop

cereal = 10.99
tea = 5.99
bottle_water = 2.99

quantity_of_cereal = 2
quantity_of_tea = 3
quantity_of_bottle_water = 5

total_cereal = cereal * quantity_of_cereal
total_tea = tea * quantity_of_tea
total_bottle_water = bottle_water * quantity_of_bottle_water

total_amount = total_cereal + total_tea + total_bottle_water

print("Cereal:", total_cereal)
print("Tea:", total_tea)
print("Bottle Water:", round(total_bottle_water, 2))
print("Total Amount:", round(total_amount, 2))
"""
"""
# A basic payslip program

employee_name = "Frank Underwood"
job_title = "President"
monthly_salary = 10000
months_worked = 8
monthly_bonus = 3000
is_currently_employed = True

# The amount they've earned so far from their monthly salary this year
total_salary = monthly_salary * months_worked

# The total salary so far plus monthly bonus
total_earnings = total_salary + (monthly_bonus * 8 )

print("Name:", employee_name)
print("Title:", job_title)
print("Salary:", monthly_salary)
print("Duration(in months):", months_worked)
print("Bonus:", monthly_bonus)
print("Employment Status:", is_currently_employed)
print("Total Salary:", total_salary)
print("Total Earnings:", total_earnings)
"""
"""
# A simple program that converts user information

age = "25"
height = "5.9"
no_of_siblings = "3"

# Converting the values into the appropriate data type
age = int(age)
height = float(height)
no_of_siblings = int(no_of_siblings)
age_in_five_years = age + 5

print("Age:", age)
print("Height:", height)
print("Siblings:", no_of_siblings)
print("Age in 5 years:", age_in_five_years)
"""
"""
# A simple shopping calculator program
product_price = "12.50"
quantity = "4"

# Converting the values into the appropriate data type for calculation
product_price = float(product_price)
quantity = int(quantity)
total = product_price * quantity

print("Price: ", product_price)
print("Quantity: ", quantity)
print("Total: ", total)
"""
"""
# A simple program that stores employee data as string

employee_name = "Frank Underwood"
age = "52"
monthly_salary = "10000"
years_of_experience = "5"

# Converting the values into the appropriate data type for calculation
employee_name = "Frank Underwood"
age = int(age)
monthly_salary = int(monthly_salary)
years_of_experience =  int(years_of_experience)

annual_salary = monthly_salary * 12
age_in_five_years = age + 5
experience_in_three_years = years_of_experience + 3

print("Name:", employee_name)
print("Age:", age)
print("Monthly Salary:", monthly_salary)
print("Experience:", years_of_experience, "years")
print("Annual Salary:", annual_salary)
print("Age in five years:", age_in_five_years)
print("Experience in three years:", experience_in_three_years)
"""
"""
# A simple store payment receipt
item_price = "20.99"
quantity_purchased = "5"
amount_paid = "200"

item_price = float(item_price)
quantity_purchased = int(quantity_purchased)
amount_paid = int(amount_paid)

total = item_price * quantity_purchased
change_owed = amount_paid - total

print("Price:", item_price)
print("Quantity:", quantity_purchased)
print("Paid:", amount_paid)
print("Total:", total)
print("Change:", change_owed)
"""
"""
# A simple account information program
account_balance = "150000"
monthly_deposit = "200000"
number_of_months = "2"
account_active_status = True

account_balance = int(account_balance)
monthly_deposit = int(monthly_deposit)
number_of_months = int(number_of_months)
balance = monthly_deposit * number_of_months + account_balance

print("Account Balance:", account_balance)
print("Monthly Deposit:", monthly_deposit)
print("Months:", number_of_months)
print("Active Status:", account_active_status)
print("Final Balance:", balance)
"""
"""
# A simple program that accepts  a user's personal information

name = input("What is your name?: ")
age = int(input("How old are you?: "))
height = float(input("What is your height?: "))
student = input("Are you a student?: ")

print("Hello", name)
print("You are", age, "years old")
print("You will be",  age + 5, "in five years")
print("You are", height, "ft tall")
print("Student:", student)
"""
"""
# A simple shopping calculator

name = input("What is your name?: ")
product = input("What product are you buying?: ")
price = float(input("How much does the tag say?: "))
quantity = int(input("How many do you want?: "))
total_cost = quantity * price

print("Name:", name)
print("Product:", product)
print("Quantity:", quantity)
print("Total:", total_cost)
"""
"""
# An employee's salary calculator
name = input("what is your name?: ")
title = input("what is your job title?: ")
monthly_salary = int(input("what is your monthly salary?: "))
months_worked = int(input("how many months have you worked for this year?: "))
annual_salary = monthly_salary * 12
total_salary = monthly_salary * months_worked

# Employee's salary summary
print("Name:", name)
print("Title:", title)
print("Monthly Salary:", monthly_salary)
print("Work Duration:", months_worked)
print("Annual Salary:", annual_salary)
print("Total Salary:", total_salary)
"""
"""
# A simple program that calculates a restaurant bill

name = input("input your name: ")
meal = input("choose a meal: ")
price = float(input("input the price: "))
quantity = int(input("input the quantity: "))
amount_paid = float(input("input the paid amount: "))

total_bill = quantity * price
change_owed = amount_paid - total_bill

print("Name:", name)
print("Meal:", meal)
print("Price:", price)
print("Quantity:", quantity)
print("Paid:", amount_paid)
print("Total Bill:", total_bill)
print("Change Owed:", change_owed)
"""
"""
# A simple trip distance calculator program
destination = input("input your destination?: ")
distance = int(input("input the distance (km): "))
fuel_efficiency = int(input("input your vehicle fuel efficiency (km/liter): "))
current_fuel = int(input("input the amount of fuel currently in the vehicle (liters): "))
passengers = int(input("input the number of passengers: "))

# Trip expenses
fuel_consumed = distance / fuel_efficiency
remaining_fuel = current_fuel - fuel_consumed

# Trip summary
print("Destination:", destination)
print("Distance(KM):", distance)
print("Fuel Efficiency(KM):", fuel_efficiency)
print("Current Fuel:", current_fuel)
print("Passengers:", passengers)
print("Fuel Consumed:", fuel_consumed)
print("Remaining Fuel:", remaining_fuel)
"""
"""
# A simple temperature advisor
temp = float(input("Enter the temperature: "))

if temp >= 30:
    print("The temperature is HOT today")
elif temp >= 20:
    print("The temperature is WARM today")
else:
    print("The temperature is COLD today")
"""
"""
# A simple game score rating program

score = float(input("What is your score?: "))

if score >= 90:
    print("Your performance is EXCELLENT")
elif score >= 70:
    print("Your performance is GOOD")
elif score >= 50:
    print("Your performance is AVERAGE")
else:
    print("Your performance is POOR")
"""
"""
# A simple movie ticket pricing program

age = int(input("input your age: "))
movie_type = input("3D or Regular: ")
standard_price = 13

# For age prices

under_13 = 6
above_13 = 8
above_18 = 10

age_prices = under_13 = above_13 = above_18

# 3D price

ticket_cost = int(age_prices + 3)

# For age under 13
if age < 13:
    print("Age:", age, "Movie type:", movie_type, "Movie price:", under_13)
else:
    print("Age:", age, "Movie type:", movie_type, "Movie price:", int(under_13 + 3))

# For age above 13
if age > 13:
    pass
else:
    pass                # Abandonned project

# For age 18 or older
if age >= 18:
    pass
else:
    pass

# For a 3D movie
if movie_type == str("3D"):
    pass
else:
    pass
"""
"""
# A simple temperature alert program
temp = float(input("Enter the temperature: "))

if temp >= 30:
    print("It's a HOT day")

else:
    print("It's not a HOT day")
"""
"""
# A game access program

age = int(input("How old are you?: "))
if age >= 18:
    print("Access granted")
else:
    print("Access denied")
"""
"""
# A parking fee program
hours = int(input("How long have you parked for?: "))
four_hours_or_less = 1000
more_than_four_hours = 2000

if hours <= 4:
    print("Your parking fee is:", four_hours_or_less)
else:
    print("Your parking fee is:", more_than_four_hours)
"""
"""
# A delivery zone program
distance = int(input("Input your distance(km): "))
if distance <= 10:
    print("Your delivery is in the LOCAL ZONE")
else:
    print("Your delivery is in the EXTENDED ZONE")
"""
"""
# Movie Theater Ticket
age = int(input("How old are you?:"))
twelve_and_under = 1000
over_twelve = 2000

if age <= 12:
    print("Your ticket price is:", twelve_and_under)
else:
    print("Your ticket price is:", over_twelve)
"""
"""
temp = float(input("Enter the temperature: "))

if temp >= 35:
    print("Extreme Heat")
elif temp >= 30:
    print("Very Hot")
elif temp >= 20:
    print("Warm")
else:
    print("cool")
"""

# A simple museum entry program
"""
age = int(input("Input your age: "))
ticket = input("Do you have a valid ticket? (yes/no): ").lower()
valid_ticket = False
if ticket == "yes":
    valid_ticket = True 

if age >= 18 and valid_ticket == True:
    print("Welcome to the museum")
else:
    print("Access Denied")
"""
"""
age = int(input("Input your age: "))
ticket = input("Do you have a valid ticket? (yes/no): ")


if age >= 18 and ticket == "yes":           # Same code as the one above
    print("Welcome to the museum")
else:
    print("Access Denied")
"""
"""
# A free delivery program

order = int(input("How much is your order?: "))
premium = input("Are you a premium member? (yes/no): ").lower()
delivery_fee = 5000


if order >= 50000 or premium == "yes":
    print("Delivery is free")
else:
    print("Delivery fee:", delivery_fee)
"""
"""
# An account security program

username = input("username: ")
password = input("password: ")

correct_username = "admin"
correct_password = "admin"

if username == correct_username and password == correct_password:
    print("Access Granted")

# elif username != correct_username and password != correct_password:
#     print("Access Denied")
                                                                        # Not neccessary
# elif username != correct_username  and password == correct_password:
#     print("Access Denied")

else:
    print("Access Denied")
"""
"""
# A weekend activity program

Day = input("What day of the week is it?: ").lower()
Weather = input("Is it raining? (yes/no): ").lower()

if (Day == "saturday" or Day == "sunday") and Weather == "no":
    print("You can go outside")
else:
    print("Stay at home")
"""
"""
# A simple age determination program

age = int(input("how old are you?: "))

result = "Adult" if age >= 18 else "Minor"

print(age)
"""
"""
temp = int(input("input the temperature: "))
result = "Hot" if temp >= 30 else "Cool"
print(result)
"""
"""
# Movie theater ticket

age = int(input("input your age: "))
ticket_price = 5000 if age >= 18 else 3000
print(ticket_price)
"""

"""
# An order program

amount = float(input("what is the order amount?: $"))
premium = input("Are you a premium member? (yes/no): ")

discount = 10
price = amount - (amount * (discount/100))

order = price if premium == "yes" else amount

print(f"${order}")
"""
""""
# A simple program that mobile data plan
data = int(input("how many GB did you use?: "))

data_charge = 2000 if data <= 5 else 3500

print(f"charge: ₦{data_charge}")
"""
"""
text = "banana"

# print(text.find("a"))

print(text.rfind("a"))
"""
"""
unicorn_profile = {
    "name": "Sparklehoof",
    "color": "Iridescent Rainbow",
    "age": 3,
    "favourite_food": "Moonbeams"
}

print(unicorn_profile )
"""
"""
num = 1
while num <= 10:
    print(num)
    num += 1
"""
"""
user = int(input("input a number: "))
while user >= 0:
    print(user)
    user -= 1
"""
"""
# A simple password program

# password = (input("Enter your password: "))
# correct_password = "python123"

# while password != correct_password:
#     print("Incorrect password")
#     password = (input(" Enter your password: "))
# print("Access Granted")

correct_password = "python123"

while True:
    password = input("Enter your password: ")

    # Checks if user didn't enter anything
    if password == "":
        print("Enter a password")
        continue

    # Checks if user's password is incorrect
    if password == correct_password:
        print("Access Granted")
        break

    # Checks if the password is wrong
    print("Incorrect password")
"""
"""
# A simple savings withdrawal program

# balance = 10000

# while balance != 0:
#     amount = int(input("Enter Amount: "))

#     if balance >= amount:
#         balance -= amount
#         print(f"Balance: {balance}")
#     else:
#         print("Insufficient Balance")
#         print(f"Balance: {balance}")

#     if balance == 0:
#         break

# A simple savings withdrawal program

savings = 10000

while savings > 0:
    withdrawal = input("how much are you withdrawing? ")

# Continues asking the user how much they want to withdraw
    if withdrawal == "":
        print("enter amount to withdraw")
        continue

    withdrawal = int(withdrawal)

# Handling larger amount
    if withdrawal > savings:
        print("Input amount is too much")
        continue
    
    savings -= withdrawal
    print(f"New balance {savings}")

    
print(f"Balance ${savings}")
"""
"""
# A number guessing program

secret_number = 7

while True
    number = input("Guess a number: ")

    if number == "":
        print("Enter a number: ")
        continue

    number = int(number)

    if number != secret_number:
            print("Guess again")

    if number == secret_number:
        print("Correct!")
        break
"""
"""
for x in range(1, 11):
    print(x)
"""

"""
num = int(input("enter a number: "))

for x in range(1, 10):              # A simple program that takes a user input and multiplies it by that number
    result = num * x
    print(f"{result}")
"""
"""
# A simple program that displays each character of a word on a new line

Word = input("Enter a word: ")

for character in Word:
    print(character)
"""
"""
num = int(input("Enter a number: "))
total = 0

for x in range(1, num +1):
    total = total + x
print(total)
"""
"""
word = input("Enter a word: ")

count = 0

for character in word:
    count = len(word)
print(count)
"""
"""
for x in range(1, 4):
    for y in range(1, 4):
        print(x, y)
"""
"""
rows = int(input("no. of rows: "))
columns = int(input("no. of columns: "))
symbols = input("enter symbol: ")

for x in range(rows):
    for y in range(columns):
        print(symbols, end=" ")
    print()
"""
"""
for x in range(6):
    for y in range(1, 6):
        print(f"{x} x {y} = {x * y}", end="\n")
    print()
"""
"""
rows = int(input("enter number of rows: "))
for x in range(1, rows +1):
    for y in range(x):
        print("*", end=" ")
    print()
"""


# courses = ["math", "compsci", "physcis", "english"]     # this is a list -- []

# print(courses[2])

# def greet():
#     print("Welcome to my website")
# greet()

# def greet(name):
#     print(f"Hello, {name}")

# greet("Adam")
# greet("John")
# greet("Sam")

# def welcome():
    # print("Hello, welcome to signature!")
# welcome()
# 

# def greeting(name):
#     print(f"Hello, {name}")

# greeting("John")
# greeting("Sam")
# greeting("Luke")

# def calculate_total(price, quantity):
#     total = price * quantity
#     return total
# result = calculate_total(50, 3)
# print(f"Your total is: {result}")

# print(0o12)


# fruits = ["apple", "banana", "cherry"]

# "banana" in fruits     # True
# "grape" in fruits      # False

# for fruit in fruits:
#     print(fruit)

# band = ["John", "Paul", "Goerge"]
# band.append("Frank")
# print(band)
# band.insert(0, "Sean")
# print(band)
# band.remove("Sean")
# print(band)
# print("John")
# band[1] = "JAmes"
# print(band)

# see = {1, 2, 4, 5}
# see.add(5)
# print(set(see))
# see.remove(5)
# see.discard(2)
# print(set(see))
# now = {2, 4, 6, 8}
# print(see | now)
# print(see ^ now)
# print(see & now)
# print(see - now)