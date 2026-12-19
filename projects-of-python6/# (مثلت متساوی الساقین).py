# (مثلت متساوی الساقین)

n = int(input('enter a number:'))
for i in range(1, n+1):
    print(" " * (n-i), end="")
    for j in range(2 * i-1):
        print("*" , end="")
    print()