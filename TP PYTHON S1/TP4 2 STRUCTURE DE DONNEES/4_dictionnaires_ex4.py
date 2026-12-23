patients = {
    "P001": {"nom": "Ahmed", "age": 25, "temperature": 37.1},
    "P002": {"nom": "Sara", "age": 30, "temperature": 36.8},
    "P003": {"nom": "Youssef", "age": 40, "temperature": 37.5}
}
for code in patients:
    print(code, patients[code])
print(patients["P002"]["nom"])
print(patients["P003"]["temperature"])
patients["P004"] = {"nom": "Fatima", "age": 35, "temperature": 37.0}
patients["P001"]["age"] = 26
somme = 0
for code in patients:
    somme = somme + patients[code]["temperature"]
print("Moyenne :", somme / len(patients))
for code in patients:
    if patients[code]["temperature"] > 37.0:
        print(patients[code]["nom"])
print("Total :", len(patients))
