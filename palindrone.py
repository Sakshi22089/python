num = int(input("Enter a number: "))
temp = num
rev = 0
while num > 0:
    s = num%10
    rev = rev *10+s
    num//=10
    if temp == rev:
        print("Palindrome Numbers")
    else:
                print("Not Palindrome Numbers")

print(121 == int(str(121) [::-1])) # used for True condition
print(121 == int(str(121) [-1::])) #used for false condition