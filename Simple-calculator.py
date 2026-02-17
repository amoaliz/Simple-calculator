print("===== Simple-calculator =====")
print("1) sum")
print("2) minus")
print("3) Multiplication")

x = int(input("Choose.: "))

a = int(input("The first number: "))
b = int(input("The second number: "))

if x == 1:
    print(f"{a} + {b} =", a + b)

elif x == 2:
    print(f"{a} - {b} =", a - b)

elif x == 3:
    print(f"{a} * {b} =", a * b)

else:
    print(" error ")
