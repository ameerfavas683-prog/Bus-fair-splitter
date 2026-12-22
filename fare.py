fare = float(input("Total fare: "))
n = int(input("How many friends? "))
people = []
for i in range(n):
    name = input("Name: ")
    people.append((float(input("Km travelled: ")), name))
people.sort()
pay = [0] * n
previous = 0
for i, (km, name) in enumerate(people):
    share = fare * (km - previous) / people[-1][0] / (n - i)
    for j in range(i, n):
        pay[j] += share
    previous = km
for (km, name), amount in zip(people, pay):
    print(name, "pays ₹", round(amount, 2))

