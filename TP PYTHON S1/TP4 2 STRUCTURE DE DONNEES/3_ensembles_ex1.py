service_A = {"P001", "P002", "P003", "P004", "P005"}
service_B = {"P003", "P004", "P006", "P007"}
print("A :", service_A)
print("B :", service_B)
print("Communs :", service_A.intersection(service_B))
print("Seulement A :", service_A.difference(service_B))
print("Seulement B :", service_B.difference(service_A))
tous = service_A.union(service_B)
print("Tous :", tous)
print("Total :", len(tous))
