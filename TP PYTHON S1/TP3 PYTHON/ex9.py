x = input("donner le text: ")
x = x.lower().replace(" ","").strip()
k = ""
for i in x:
    k = f"{i}{k}"
if k == x:
    print("palindrome")
else:
    print("n'pas apalindrome")
