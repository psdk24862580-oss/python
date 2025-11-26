num = int(input("Enter a number: "))
digits = str(num)
power = len(digits)
if sum(int(d)**power for d in digits) == num:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
