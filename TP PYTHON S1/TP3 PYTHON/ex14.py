s = input("donner text: ").lower()
c = ""
for i in s:
    if not i in c:
        c+=i
print(c)
