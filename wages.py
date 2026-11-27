name = input("Enter employyee's name: ")
daily_wages = float(input("Enter daily wage(rs.): "))
working_days = int(input("Enter number of working days: "))

total_wages = daily_wages * working_days

print("\n --Payment Summarry--")
print(f"Employee Name: {name}")
print(f"Total wages payable: rs {total_wages}:")