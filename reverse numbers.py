#input number greater then 1
n = int(input("Enter the number you want to n: "))

# print the numbers n to 1
print ("numbers from {0} to {1} are:".format(n, 1))

#loop for printing the numbers in reverse
for i in range(n, 0,-1):
    print(i)