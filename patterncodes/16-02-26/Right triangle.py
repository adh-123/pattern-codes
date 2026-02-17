r=5
c=5
for i in range(r):
    for j in range(c):
        if j<=i:
            print("*",end="")
        else:
            print(end=" ")
    print()