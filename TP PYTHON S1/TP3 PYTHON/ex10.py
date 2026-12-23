n = int(input("donner le nombre"))
def fact(k):
    t=1
    for i in range(1,k+1):
        t*=i
    return t
k=0
for i in str(n):
    k += fact(int(i))

if k == n:
    print("fort")
else:
    print("n'pas fort")


