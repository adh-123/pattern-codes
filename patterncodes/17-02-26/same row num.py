r=4
c=4
for i in range(r):
    for j in range(c):
        if i>=j:
            print(i+1,end=" ")
        else:
            print(end="")
    print()