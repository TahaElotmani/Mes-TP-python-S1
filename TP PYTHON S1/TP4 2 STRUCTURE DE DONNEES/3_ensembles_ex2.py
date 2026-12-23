ID = ["EQ001", "EQ002", "EQ003", "EQ002", "EQ004", "EQ001", "EQ005", "EQ003"]
uniques = set(ID)
print(uniques)
print("Uniques :", len(uniques))
print("Liste :", len(ID), "Ensemble :", len(uniques))
for x in uniques:
    if ID.count(x) > 1:
        print(x, "apparaît", ID.count(x), "fois")
