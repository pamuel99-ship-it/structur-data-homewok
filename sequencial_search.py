# Sequential Search to find a letter

name = "PATRICIA"

data = list(name)

print("Data:", data)

search = "A"
found = False

for i in range(len(data)):
    if data[i] == search:
        print("Letter", search, "found at index", i)
        found = True
        break

if not found:
    print("Letter not found")
