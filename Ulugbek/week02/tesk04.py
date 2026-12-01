namber=int(input("видите число:"))
for i in list(range(1, namber+1)):
    if i in range(1,10):
        print(f"{i}x{i}={i**2}")
