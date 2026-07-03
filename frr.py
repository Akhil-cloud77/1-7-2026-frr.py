# 1. Countdown Timer

import time

for i in range(10, 0, -1):
    print(i)
    time.sleep(1)

print("Boom!")

# 2. Find the Lucky Number (Divisible by 7)
for i in range(1, 101):
    if i % 7 == 0:
        print(i)

# 3. Calculate the Game Score Total
scores = [50, 65, 70]

total = 0
for score in scores:
    total += score

print("Total Score =", total)

# 4. Multiplication Table of 5
for i in range(1, 11):
    print("5 x", i, "=", 5 * i)

# 5. Count the Number of Vowels
text = input("Enter a string: ")

count = 0
for ch in text.lower():
    if ch in "aeiou":
        count += 1

print("Vowels =", count)

# 6. Swap Two Numbers Without Temporary Variable
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

a = a + b
b = a - b
a = a - b

print("After Swapping")
print("a =", a)
print("b =", b)

# 7. ATM Withdrawal
balance = 1000
withdrawals = [100, 200, 150]

for amount in withdrawals:
    balance -= amount

print("Remaining Balance =", balance)

# 8. Find Highest Marks
marks = [45, 78, 89, 66]

highest = marks[0]

for mark in marks:
    if mark > highest:
        highest = mark

print("Highest Marks =", highest)

# 9. Number Guess Check
guess = 25

for i in range(1, 51):
    if i == guess:
        print("Number Found:", i)
        break

# 10. Count Even Numbers Between 1 and 10
count = 0

for i in range(1, 11):
    if i % 2 == 0:
        count += 1

print("Even Numbers =", count)

# 11. Reverse a String
text = "python"

reverse = ""

for ch in text:
    reverse = ch + reverse

print("Reversed String =", reverse)

# 12. Shopping Cart Total
prices = [100, 250, 75]

total = 0

for price in prices:
    total += price

print("Total Price =", total)
# 13. Rocket Launch Countdown
for i in range(20, 0, -1):
    print(i)

print("Launch Successful!")

# 14. Count Uppercase Letters
text = "PyThOnPrOgRaM"

count = 0

for ch in text:
    if ch.isupper():
        count += 1

print("Uppercase Letters =", count)

# 15. Calculate String Length Without len()
text = "programming"

count = 0

for ch in text:
    count += 1

print("Length =", count)

# 16. Check Palindrome
text = "madam"

reverse = ""

for ch in text:
    reverse = ch + reverse

if text == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")

# 17. Find Second Largest Number
numbers = [10, 45, 23, 89, 67]

largest = second = numbers[0]

for num in numbers:
    if num > largest:
        second = largest
        largest = num
    elif num > second and num != largest:
        second = num

print("Second Largest =", second)

# 18. Simple Interest for Each Year
principal = 1000
rate = 5

for year in range(1, 6):
    interest = (principal * rate * year) / 100
    print("Year", year, "Interest =", interest)

# 19. Sum of Odd Numbers from 1 to 50
total = 0

for i in range(1, 51):
    if i % 2 != 0:
        total += i

print("Sum =", total)

# 20. Apply 10% Discount
prices = [500, 1000, 1500]

for price in prices:
    discount_price = price - (price * 10 / 100)
    print("Discounted Price =", discount_price)

# 21. Check Perfect Number
num = int(input("Enter a number: "))

sum = 0

for i in range(1, num):
    if num % i == 0:
        sum += i

if sum == num:
    print("Perfect Number")
else:
    print("Not a Perfect Number")

# 22. Check Automorphic Number
num = int(input("Enter a number: "))

square = num * num

if str(square).endswith(str(num)):
    print("Automorphic Number")
else:
    print("Not an Automorphic Number")

# 23. Fibonacci Series
n = int(input("Enter number of terms: "))

a = 0
b = 1

for i in range(n):
    print(a)
    a, b = b, a + b

# 24. Check Harshad Number
num = int(input("Enter a number: "))

sum = 0

for digit in str(num):
    sum += int(digit)

if num % sum == 0:
    print("Harshad Number")
else:
    print("Not a Harshad Number")
