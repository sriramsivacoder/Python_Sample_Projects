Expenses={}
total=0
print("--------The the Letter q to quit in the Product Input-------")
while True:
    product=input("Enter the Product: ")
    if(product.lower()=='q'):
        break
    price=int(input(f"Enter the Price of {product}: "))
    Expenses[product]=price
    total+=price
for pro,pr in Expenses.items():
    print(f"   {pro}               :",pr)
print()
print("-------------------------------")
print(f"Total Expenses is         :{total} ")
print("-------------------------------")
    

    
