n = int(input("Enter The Value Of n : "))

# print the numbers from n to 1
print("Numbers From {0} to {1} are :".format(n, 1))
for i in range(n, 0, -1):
    print(i, end=" ")