#it is used for amstrong
# 153(3digit number)
# digit 1,5,3
# number=3
# Convert number to string to count digits

n = 153
temp = n
sum = 0

while temp > 0:
    digit = temp % 10
    sum = sum+ digit *digit*digit
    temp //= 10

if n == sum:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")

print(sum)




