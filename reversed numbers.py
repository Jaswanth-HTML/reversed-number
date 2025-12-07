num = int(input("Enter a number: "))

print(f"numbers from {0} to {1} are: ".format(num, 1))

for i in range(num, 0, -1):
    print(i)