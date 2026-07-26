n = int(input( "Enter the month number (1-12): "))
if n in [4, 6, 9, 11]:
    print("30 days")
elif n == 2:
    print("28 or 29 days")
else:
    print("31 days")   