# n=5
# for i in range(n):
#     for i in range(n):
#         print("*",end="")
#     print()    
    
# n = 5
# for i in range(n):
#     for j in range(i + 1):
#         print("*", end="")
#     print()

# n=5
# for i in range(n):
#     for j in range(n-i):
#         print("*",end="")
#     print()
# n = 5
# for i in range(n):
#     print(" " * (n - i - 1) + "* " * (i+1))
# for i in range(n - 2, -1, -1):
#     print(" " * (n - i - 1) + "* " * (i+1))
# n = int(input("Enter a number: "))
# s = 0
# t = n
# while t > 0:
#     d = t % 10
#     s += d ** len(str(n))
#     t //= 10
# if s == n:
#     print("Armstrong Number")
# else:
#     print("Not an Armstrong Number")
# n = 5
# for i in range(n):
#     for j in range(n):
#         if i==0 or i==n-1 or j==0 or j==n-1:
#             print("*",end="")
#         else:
#             print(" ",end="")
#     print()

n = 5
for i in range(n):
    num = 1
    for j in range(i+1):
        print(num, end=" ")
        num = num * (i-j)//(j+1)
    print()
    
n = 5
for i in range(n):
    print(" " * (n - i), end="")
    num = 1
    for j in range(i + 1):
        print(num, end=" ")
        num = num * (i - j) // (j + 1)
    print()