number = int(input("Enter your number"))
digits = len(str(number))
resultnumber = 0
temp = number
while temp>0:
    digit = temp%10
    resultnumber += digit ** digits
    temp //=10
if number == resultnumber:
    print(number,"It is an Armstrong number")
else:
    print(number,"It is not an Armstrong number")