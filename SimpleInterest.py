p=float(input("Enter the principal amount: "))
t=int(input("Enter the time (in years): "))
r=float(input("Enter rate of interest per annum: "))
SI=(p*r*t)/100.0
print(f"Principle: {p}")
print(f"Interest: {SI}")
print(f"Amount: ",SI+p)
print("Aditya Kumar")