r=4
c=4
for i in range(r):
    for j in range(c):
        if i>=j:

         print(chr(65+j),end=" ")
        else:
           print(end='')
    print()