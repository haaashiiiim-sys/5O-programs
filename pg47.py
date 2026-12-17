total = 0
count = 0

n = int(input("Enter number of products: "))

for i in range(1, n + 1):
    name = input("Enter product name: ")
    price = float(input("Enter product price:$ "))

    if price > 0:
        total = total + price
        count = count + 1
        print(name, "added to cart")
    else:
        print("Invalid price!")

print("\n----- SHOPPING BILL -----")
print("Total items purchased:", count)
print("Final bill: ₹", total)
