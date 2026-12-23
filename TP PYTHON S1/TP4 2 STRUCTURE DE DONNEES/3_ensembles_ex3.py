groupe_A = {"Python", "C", "SQL", "Git"}
groupe_B = {"Python", "Java", "SQL", "Linux"}
print("Communes :", groupe_A.intersection(groupe_B))
print("Propres à A :", groupe_A.difference(groupe_B))
print("Propres à B :", groupe_B.difference(groupe_A))
print("Toutes :", groupe_A.union(groupe_B))
print("A possède tout B :", groupe_B.issubset(groupe_A))
