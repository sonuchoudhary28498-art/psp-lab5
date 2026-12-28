#power sum of digits

n = int(input("Enter a number: "))
p = int(input("Enter power: "))

temp = n
total = 0

while n > 0:
    digit = n % 10
    total = total + digit ** p
    n = n // 10

print("Power sum of digits =", total)