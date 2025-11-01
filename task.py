# i = 1
# for i in range(1, 6):
#     print(i)

# # This code prints numbers from 1 to 5, each on a new line.

# while (i <= 50):
#     print(i)
#     i += 1
# # This code prints numbers from 1 to 50, each on a new line.

# i = 0
# l = [1, 2, 3, 4, 5]
# while (i < len(l)):
#     print(l[i])
#     i += 1
# # This code will raise an error because len(i) is invalid since i is an integer,

# for i in l:
#     print(i)

# t = (1, 2, 3, 4, 5)
# for i in t:
#     print(i)
# else:
#     print("Tuple iteration completed.")

# s = "Hello"
# for i in s:
#     print(i)

# for i in range(100):
#     if i % 2 == 0:
#         print(i)
#     else:
#         continue
# This code prints even numbers starting from 0, but stops at the first odd number (1).

# Practice Problems
# Question 1:
num = int(input("Enter a number to print its multiplication table: "))

for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
    

# Question 2:
l = ["Areeb", "Hassan", "Khan", "Python"]
for name in l:
    if name.startswith("A"):
        print(f"Hello, {name}!")

# Question 3:
i = 1
while(i<=10):
    print(f"{num} x {i} = {num * i}")
    i += 1

# Question 4:
n = int(input("Enter a number to find its prime factors: "))
for i in range(1 , n):
    if n % i == 0:
        print("Number is not prime")
        break
    else:
        print("Number is prime")

# Question 5:
i= 0
sum = 0
n = int(input("Enter a number to find the sum of natural numbers up to that number: "))
while(i < n):
    sum = sum + i
    i += 1
print(sum)

# Question 6:
n = int(input("Enter a number to find its factorial: "))
factorial = 1
for i in range(1, n + 1):
    factorial = factorial * i
print(factorial)

# Question 7:
n = int(input("Enter number of stars: "))
for i in range(1, n + 1):
    print(" " * (n-i), end="")
    print("*" * (2*i-1), end="")
    print("\n")

# Question 8:
for i in range (1, n + 1):
    print("*" * i, end="")
    print("")

# Question 9:
for i in range (1, n + 1):
    if i == 1 or i == n:
        print("*" * n, end="")
    else:
        print("*", end="")
        print(" " * (n - 2), end="")
        print("*", end="")    
    print("")

# Question 10:(print reverse table of a give number)
num = int(input("Enter a number to print its reverse multiplication table: "))
for i in range(10, 0, -1):
    print(f"{num} x {i} = {num * i}")