N = int(input("donner N: "))
for i in range(2,N+1):
    p =0
    for j in range(2, i//2):
        if i % j ==0:
            p =1
            break
    if p == 0:
        print(i)


