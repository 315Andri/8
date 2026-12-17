```python
# 1
text = "привіт мене звати Андрій"
slova = text.split()

for i, x in enumerate(slova):
    print(i + 1, x)


# 2
a = [1, 2, 1, 3, 2, 4]
b = []

for i, x in enumerate(a):
    if x not in b:
        b.append(x)
        print(i)

print(b)

# 3
a = ["Європа", "Азія"]
a.append("Африка")
a.append("Австралія")
a.append("Антарктида")
a.append("Північна Америка")
a.append("Південна Америка")

a.sort()
print(a)

# 4
a = [["Андрій", "Іванов"], ["Олег", "Петренко"], ["Андрій", "Коваль"]]

b = 0

for x in a:
    if x[0] == "Андрій":
        b = b + 1

print(b)
```