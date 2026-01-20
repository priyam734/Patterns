# print a single star
print("*")

# print a single star in center
print("    *    ")

# print a single star with new line before
print("\n*")

# print a single star with tab before
print("\t*")

# print 5 stars in a row
print("*****")

# print same number of stars using n
n = 5
print("*" * n)

# print 5 stars in a column
for i in range(5):
    print("*")

# print a square of stars (n x n)
n = 10
for i in range(n):
    print("*" * n)

# print a right-angled triangle of stars
n = 5
for i in range(1, n + 1):
    print("*" * i)
# height of the letter L in single loop
n = 7
for i in range(n):
    if i == n - 1:
        print("*" * 5)
    else:
        print("*")
# print a square of stars (n x n) using nested loop
n = 5
for i in range(n):
    for j in range(n):
        print("*", end="")
    print()
    # print all characters from A to Z in single line by ascii values
for i in range(65, 91):
    print(chr(i), end=" ")
print()
# print all characters from a to z in single line by ascii values
for i in range(97, 123):

    print(chr(i), end=" ")
    # print my name priyam in vertical manner
print()
name = "priyam"
for char in name:
    print(char)
# print circle of stars
n = 10
for i in range(n):
    for j in range(n):
        if (i == 0 or i == n - 1) and (j > 1 and j < n - 2):
            print("*", end="")
        elif (j == 0 or j == n - 1) and (i > 1 and i < n - 2):
            print("*", end="")
        else:
            print(" ", end="")
    print()
# print hollow square of stars
n = 6
for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()
    # print coloumn numbers 6 row 4 stars
n = 6
m = 4
for i in range(m):
    for j in range(n):
        print(j + 1, end="")
    print()
